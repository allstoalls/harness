# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4, unit_071eec8ac670, unit_2abf66c5db29, unit_4d89f1d7a209, unit_5e223c5a54fc, unit_66cd12e18018, unit_88a0b801dd28, unit_958813c7e5b7, unit_963d89728c4c, unit_9cf40e83cb9a, unit_b3812b289ee3, unit_cd8f1bf3f4c0, unit_d6ab9f6c6ccb, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_4 as unit_2abf66c5db29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_9 as unit_963d89728c4c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f1652d7c4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_9977c4e5ba.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("reduxImpl")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(2.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b, invoke, clone, state._function_code(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_3, value_4, value_5, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = state.global____npm_cache_packages_087394cbb9aede56c3_8e4e690c31.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = state.global____npm_cache_packages_087394cbb9aede56c3_9977c4e5ba.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("reduxImpl")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = state.global____npm_cache_packages_087394cbb9aede56c3_4d473bbe2d.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("Map")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = _Vector([], 0)
                        local_t2p_l12_ce5cecb714_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l12_ce5cecb714_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_27, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("getTrackedConnectionState")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                def value_43():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_43()
                    return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_e1d6895f9f), (state, ))
                value_44 = _roots.keep(value_43())
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_38, value_39, value_40, value_41, value_42, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = state.global____npm_cache_packages_087394cbb9aede56c3_391f4e7c4c.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("extractConnectionInformation")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(3.0)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(True)
                _stmt_stack[-1].append(value_55)
                def value_56():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_e940e5bef2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_56()
                    return _Function(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_e940e5bef2, invoke, clone, state._function_code(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_e940e5bef2), (state, ))
                value_57 = _roots.keep(value_56())
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_51, value_52, value_53, value_54, value_55, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = state.global____npm_cache_packages_087394cbb9aede56c3_c21eae7d88.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("devtoolsImpl")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(1.0)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                def value_69():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_69()
                    return _Function(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445, invoke, clone, state._function_code(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445), (state, ))
                value_70 = _roots.keep(value_69())
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_64, value_65, value_66, value_67, value_68, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = state.global____npm_cache_packages_087394cbb9aede56c3_ccb792ed08.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = state.global____npm_cache_packages_087394cbb9aede56c3_c21eae7d88.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("devtoolsImpl")
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = state.global____npm_cache_packages_087394cbb9aede56c3_af632a4efd.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("parseJsonThen")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(2.0)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("")
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(False)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(True)
                _stmt_stack[-1].append(value_89)
                def value_90():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_90()
                    return _Function(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f, invoke, clone, state._function_code(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f), (state, ))
                value_91 = _roots.keep(value_90())
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_85, value_86, value_87, value_88, value_89, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = state.global____npm_cache_packages_087394cbb9aede56c3_3398c545c5.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("subscribeWithSelectorImpl")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(1.0)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("")
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(False)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                def value_103():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_103()
                    return _Function(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257, invoke, clone, state._function_code(unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257), (state, ))
                value_104 = _roots.keep(value_103())
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_98, value_99, value_100, value_101, value_102, value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_107)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_109 = state.global____npm_cache_packages_087394cbb9aede56c3_84adbe6124.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = state.global____npm_cache_packages_087394cbb9aede56c3_3398c545c5.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("subscribeWithSelectorImpl")
                _stmt_stack[-1].append(value_113)
                value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_112, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_110, value_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_117 = state.global____npm_cache_packages_087394cbb9aede56c3_4676c1257b.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("combine")
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(2.0)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(False)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                def value_124():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_124()
                    return _Function(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd, invoke, clone, state._function_code(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd), (state, ))
                value_125 = _roots.keep(value_124())
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_119, value_120, value_121, value_122, value_123, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_128)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_130 = state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("toThenable")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(1.0)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(False)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                def value_137():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e69055e179(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_137()
                    return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e69055e179, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e69055e179), (state, ))
                value_138 = _roots.keep(value_137())
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_132, value_133, value_134, value_135, value_136, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_141)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = state.global____npm_cache_packages_087394cbb9aede56c3_0313a76909.get()
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("oldImpl")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(2.0)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("")
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(False)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(True)
                _stmt_stack[-1].append(value_149)
                def value_150():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_150()
                    return _Function(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e, invoke, clone, state._function_code(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e), (state, ))
                value_151 = _roots.keep(value_150())
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_145, value_146, value_147, value_148, value_149, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = state.global____npm_cache_packages_087394cbb9aede56c3_0096e51c9c.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell("newImpl")
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(2.0)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("")
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(False)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(True)
                _stmt_stack[-1].append(value_162)
                def value_163():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_c4de2222e5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_163()
                    return _Function(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_c4de2222e5, invoke, clone, state._function_code(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_c4de2222e5), (state, ))
                value_164 = _roots.keep(value_163())
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_158, value_159, value_160, value_161, value_162, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_157, value_167)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_169 = state.global____npm_cache_packages_087394cbb9aede56c3_0663b3565f.get()
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell("persistImpl")
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(2.0)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(False)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(True)
                _stmt_stack[-1].append(value_175)
                def value_176():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_176()
                    return _Function(unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920, invoke, clone, state._function_code(unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_21e1cfa920), (state, ))
                value_177 = _roots.keep(value_176())
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_171, value_172, value_173, value_174, value_175, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_170, value_180)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_182 = state.global____npm_cache_packages_087394cbb9aede56c3_d60a5945f8.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = state.global____npm_cache_packages_087394cbb9aede56c3_0663b3565f.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("persistImpl")
                _stmt_stack[-1].append(value_186)
                value_187 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_185, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_188)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa = False
def fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, local_t2p_l231_a364d5672e_4, local_t2p_l232_30d45adcf1_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa, unit_176a4f69985d, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa = True
    with state._heap.frame(state, (local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, local_t2p_l231_a364d5672e_4, local_t2p_l232_30d45adcf1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l227_2d4d13c241_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l228_6a7fb1bc94_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l232_30d45adcf1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l229_5aaa784563_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l230_8e22a7c75d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l232_30d45adcf1_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_e141656d14(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e280258c59 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e280258c59(state, local_t2p_l826_eb84f48600_0, local_t2p_l827_cb9fe9de61_1, local_t2p_l828_23cbb029ff_2, local_t2p_l829_99e41982d7_3, local_t2p_l830_503ec3ddf1_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e280258c59"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e280258c59, unit_3d0c4d3b503e, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e280258c59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e280258c59 = True
    with state._heap.frame(state, (local_t2p_l826_eb84f48600_0, local_t2p_l827_cb9fe9de61_1, local_t2p_l828_23cbb029ff_2, local_t2p_l829_99e41982d7_3, local_t2p_l830_503ec3ddf1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l831_ccd751c3fb_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l831_ccd751c3fb_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l831_ccd751c3fb_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l830_503ec3ddf1_4.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_9, value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l831_ccd751c3fb_6
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l829_99e41982d7_3.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_14, value_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l831_ccd751c3fb_6
                    value_19 = value_18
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00 = False
def fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00(state, local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1, local_t2p_l849_f06c4e3c00_2, local_t2p_l850_0b696ecda2_3, local_t2p_l851_e0ba5d4a20_4, local_t2p_l852_424eb2d74c_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00, unit_51912b912434, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_3bb0f3af00 = True
    with state._heap.frame(state, (local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1, local_t2p_l849_f06c4e3c00_2, local_t2p_l850_0b696ecda2_3, local_t2p_l851_e0ba5d4a20_4, local_t2p_l852_424eb2d74c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l847_6e7a22aa7c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l848_a567c30fd7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l852_424eb2d74c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l849_f06c4e3c00_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l850_0b696ecda2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l852_424eb2d74c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_f15b40501c(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4(state, local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3, local_t2p_l879_00509f165a_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4, unit_b3812b289ee3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_2a6cfd4fe4 = True
    with state._heap.frame(state, (local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3, local_t2p_l879_00509f165a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l875_a1e9e482e6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l879_00509f165a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l876_47a0f54ff9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l877_419d30831f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l879_00509f165a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_1afc77d61c(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_04f587f0e2 = False
def fn____npm_cache_packages_087394cbb9aede56c3_04f587f0e2(state, local_t2p_l943_4bfd2f2df0_0, local_t2p_l944_216d3a158f_1, local_t2p_l945_8ae1cd3c16_2, local_t2p_l946_98d75d0a2a_3, local_t2p_l947_dfaeb78d22_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_04f587f0e2"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_04f587f0e2, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_04f587f0e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_04f587f0e2 = True
    with state._heap.frame(state, (local_t2p_l943_4bfd2f2df0_0, local_t2p_l944_216d3a158f_1, local_t2p_l945_8ae1cd3c16_2, local_t2p_l946_98d75d0a2a_3, local_t2p_l947_dfaeb78d22_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l947_dfaeb78d22_4.get()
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
                        value_10 = local_t2p_l943_4bfd2f2df0_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        with _roots.heap.scope_context:
                            try:
                                value_14 = _Vector([], 0)
                                local_t2p_l948_6a49b6293e_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l948_6a49b6293e_14)
                            value_17 = value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("get")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(True)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_18, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _roots.keep(_Vector([value_22], 1))
                        local_t2p_l949_8b2ab5495f_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l949_8b2ab5495f_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("cb")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_7, value_9, value_27, value_28, value_29)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_436cf39909 = False
def fn____npm_cache_packages_087394cbb9aede56c3_436cf39909(state, local_t2p_l1042_a61ab5391d_0, local_t2p_l1043_5ebca06a31_1, local_t2p_l1044_8a09be45bd_2, local_t2p_l1045_ab2d5a769b_3, local_t2p_l1046_8a5979f102_4, local_t2p_l1047_ebda1aa032_5, local_t2p_l1048_766e164b27_6, local_t2p_l1049_1a0bc7ea77_7):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_436cf39909"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_436cf39909, unit_66cd12e18018
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_436cf39909:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_436cf39909 = True
    with state._heap.frame(state, (local_t2p_l1042_a61ab5391d_0, local_t2p_l1043_5ebca06a31_1, local_t2p_l1044_8a09be45bd_2, local_t2p_l1045_ab2d5a769b_3, local_t2p_l1046_8a5979f102_4, local_t2p_l1047_ebda1aa032_5, local_t2p_l1048_766e164b27_6, local_t2p_l1049_1a0bc7ea77_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1042_a61ab5391d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1043_5ebca06a31_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1044_8a09be45bd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1045_ab2d5a769b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1049_1a0bc7ea77_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1046_8a5979f102_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1047_ebda1aa032_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_bb1de2b484(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_22c6fc1baf = False
def fn____npm_cache_packages_087394cbb9aede56c3_22c6fc1baf(state, local_t2p_l1190_7168b3a1f4_0, local_t2p_l1191_f17017950f_1, local_t2p_l1192_c7aab0fa79_2, local_t2p_l1193_dbd913d0dd_3, local_t2p_l1194_eb8a6869ea_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_22c6fc1baf"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_22c6fc1baf, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_22c6fc1baf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_22c6fc1baf = True
    with state._heap.frame(state, (local_t2p_l1190_7168b3a1f4_0, local_t2p_l1191_f17017950f_1, local_t2p_l1192_c7aab0fa79_2, local_t2p_l1193_dbd913d0dd_3, local_t2p_l1194_eb8a6869ea_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1190_7168b3a1f4_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1195_3eea0226e0_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1195_3eea0226e0_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1195_3eea0226e0_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "delete"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1196_a0afc2fcaa_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1196_a0afc2fcaa_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1195_3eea0226e0_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1196_a0afc2fcaa_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1197_7d28133d04_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1197_7d28133d04_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1197_7d28133d04_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1195_3eea0226e0_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1196_a0afc2fcaa_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l1191_f17017950f_1.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l1198_5d4ea10ee2_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l1198_5d4ea10ee2_31)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf = False
def fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf(state, local_t2p_l1328_df27689e03_0, local_t2p_l1329_27b9b079a7_1, local_t2p_l1330_c9453930cf_2, local_t2p_l1331_4485f46601_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf, unit_66cd12e18018, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_37e70da8cf = True
    with state._heap.frame(state, (local_t2p_l1328_df27689e03_0, local_t2p_l1329_27b9b079a7_1, local_t2p_l1330_c9453930cf_2, local_t2p_l1331_4485f46601_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1331_4485f46601_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1328_df27689e03_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1329_27b9b079a7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1331_4485f46601_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1331_4485f46601_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_4dfabc5930(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4(state, local_t2p_l1367_ce48224e42_0, local_t2p_l1368_9f37d3b063_1, local_t2p_l1369_e6ab000651_2, local_t2p_l1370_e51ccdc48c_3, local_t2p_l1371_3aa010e72e_4, local_t2p_l1372_b4130465be_5, local_t2p_l1373_3dd7f02064_6):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4, unit_88a0b801dd28
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_5be9531bd4 = True
    with state._heap.frame(state, (local_t2p_l1367_ce48224e42_0, local_t2p_l1368_9f37d3b063_1, local_t2p_l1369_e6ab000651_2, local_t2p_l1370_e51ccdc48c_3, local_t2p_l1371_3aa010e72e_4, local_t2p_l1372_b4130465be_5, local_t2p_l1373_3dd7f02064_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1367_ce48224e42_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1368_9f37d3b063_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1369_e6ab000651_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1373_3dd7f02064_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1370_e51ccdc48c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1371_3aa010e72e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3 = False
def fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3(state, local_t2p_l1397_5bbd5d7212_0, local_t2p_l1398_3ea74f2555_1, local_t2p_l1399_366d1f1bdd_2, local_t2p_l1400_13202c67ed_3, local_t2p_l1401_297f19986d_4, local_t2p_l1402_bacab908d2_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3, unit_958813c7e5b7, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_34b012ffe3 = True
    with state._heap.frame(state, (local_t2p_l1397_5bbd5d7212_0, local_t2p_l1398_3ea74f2555_1, local_t2p_l1399_366d1f1bdd_2, local_t2p_l1400_13202c67ed_3, local_t2p_l1401_297f19986d_4, local_t2p_l1402_bacab908d2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1397_5bbd5d7212_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1398_3ea74f2555_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1402_bacab908d2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1399_366d1f1bdd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1400_13202c67ed_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1402_bacab908d2_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_032af7408c(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_2baf848749 = False
def fn____npm_cache_packages_087394cbb9aede56c3_2baf848749(state, local_t2p_l1656_22616d5f26_0, local_t2p_l1657_176301b59b_1, local_t2p_l1658_8720df9d88_2, local_t2p_l1659_bbf23fe095_3, local_t2p_l1660_fd26f1426b_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_2baf848749"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_2baf848749, unit_963d89728c4c
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_2baf848749:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_9 as unit_963d89728c4c
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_2baf848749 = True
    with state._heap.frame(state, (local_t2p_l1656_22616d5f26_0, local_t2p_l1657_176301b59b_1, local_t2p_l1658_8720df9d88_2, local_t2p_l1659_bbf23fe095_3, local_t2p_l1660_fd26f1426b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1656_22616d5f26_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1660_fd26f1426b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1657_176301b59b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1658_8720df9d88_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_8f310f1a20(state, value_7, value_9, value_11, value_13)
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
