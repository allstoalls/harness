# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_29700e250e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29700e250e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l1_135d58562b_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l1_135d58562b_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_96ad2f7f90 = False
def fn____npm_cache_packages_e149b34141797f1bdf_96ad2f7f90(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_96ad2f7f90"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_96ad2f7f90, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_96ad2f7f90:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_96ad2f7f90 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("lt")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("_lt")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_4()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_1, value_2, value_3, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("lte")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("_lte")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("gt")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("_gt")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_20()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_17, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("gte")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("_gte")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_27)
                def value_28():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_28()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_29 = _roots.keep(value_28())
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_25, value_26, value_27, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("positive")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("_positive")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_35)
                def value_36():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_36()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_37 = _roots.keep(value_36())
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_33, value_34, value_35, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("negative")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("_negative")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_43)
                def value_44():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_44()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_45 = _roots.keep(value_44())
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_41, value_42, value_43, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("nonpositive")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("_nonpositive")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_52()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_49, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("nonnegative")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("_nonnegative")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_59)
                def value_60():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_60()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_61 = _roots.keep(value_60())
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_57, value_58, value_59, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("multipleOf")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("_multipleOf")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_68()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_65, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("maxSize")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("_maxSize")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_75)
                def value_76():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_76()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_77 = _roots.keep(value_76())
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_73, value_74, value_75, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("minSize")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("_minSize")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_83)
                def value_84():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_84()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_85 = _roots.keep(value_84())
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_81, value_82, value_83, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("size")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("_size")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_91)
                def value_92():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_92()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_93 = _roots.keep(value_92())
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_89, value_90, value_91, value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("maxLength")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("_maxLength")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_99)
                def value_100():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_100()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_101 = _roots.keep(value_100())
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_97, value_98, value_99, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("minLength")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("_minLength")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_107)
                def value_108():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_108()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_109 = _roots.keep(value_108())
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_105, value_106, value_107, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("length")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("_length")
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_115)
                def value_116():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_116()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_117 = _roots.keep(value_116())
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_113, value_114, value_115, value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("regex")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("_regex")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_123)
                def value_124():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_124()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_125 = _roots.keep(value_124())
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_121, value_122, value_123, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("lowercase")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("_lowercase")
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_131)
                def value_132():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_132()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_133 = _roots.keep(value_132())
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_129, value_130, value_131, value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("uppercase")
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("_uppercase")
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_139)
                def value_140():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_140()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_141 = _roots.keep(value_140())
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_137, value_138, value_139, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("includes")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("_includes")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_147)
                def value_148():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_148()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_149 = _roots.keep(value_148())
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_145, value_146, value_147, value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("startsWith")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("_startsWith")
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_155)
                def value_156():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_156()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_157 = _roots.keep(value_156())
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_153, value_154, value_155, value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell("endsWith")
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("_endsWith")
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_163)
                def value_164():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_164()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_165 = _roots.keep(value_164())
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_161, value_162, value_163, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell("property")
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("_property")
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_171)
                def value_172():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_172()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_173 = _roots.keep(value_172())
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_169, value_170, value_171, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("properties")
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("_properties")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_179)
                def value_180():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_180()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_181 = _roots.keep(value_180())
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_177, value_178, value_179, value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("mime")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("_mime")
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_187)
                def value_188():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_188()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_189 = _roots.keep(value_188())
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_185, value_186, value_187, value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("overwrite")
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("_overwrite")
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_195)
                def value_196():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_196()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_197 = _roots.keep(value_196())
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_193, value_194, value_195, value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("normalize")
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("_normalize")
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_203)
                def value_204():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_204()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_205 = _roots.keep(value_204())
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_201, value_202, value_203, value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("trim")
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell("_trim")
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_211)
                def value_212():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_212()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_213 = _roots.keep(value_212())
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_209, value_210, value_211, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("toLowerCase")
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell("_toLowerCase")
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_219)
                def value_220():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_220()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_221 = _roots.keep(value_220())
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_217, value_218, value_219, value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell("toUpperCase")
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("_toUpperCase")
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_227)
                def value_228():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_228()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_229 = _roots.keep(value_228())
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_225, value_226, value_227, value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell("slugify")
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell("_slugify")
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("../core/index.js")
                _stmt_stack[-1].append(value_235)
                def value_236():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
                    def clone():
                        return value_236()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
                value_237 = _roots.keep(value_236())
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, value_233, value_234, value_235, value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = _roots.keep(_Vector([value_8, value_16, value_24, value_32, value_40, value_48, value_56, value_64, value_72, value_80, value_88, value_96, value_104, value_112, value_120, value_128, value_136, value_144, value_152, value_160, value_168, value_176, value_184, value_192, value_200, value_208, value_216, value_224, value_232, value_240], 30))
                local_t2p_l2_2f5406a576_241 = _roots.bind(_Cell(value_241))
            except (_Return, _Thrown) as _stmt_error:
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
                value_243 = local_t2p_l2_2f5406a576_241
                _roots.operands[0].append(value_243)
                return value_243
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37 = False
def fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_9e93d13744(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e93d13744"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151 = False
def fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_29700e250e(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_29700e250e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_29700e250e), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb0d13c85c = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb0d13c85c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb0d13c85c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb0d13c85c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb0d13c85c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb0d13c85c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_e149b34141797f1bdf_a0d5f02e12(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a0d5f02e12"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151(state)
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
