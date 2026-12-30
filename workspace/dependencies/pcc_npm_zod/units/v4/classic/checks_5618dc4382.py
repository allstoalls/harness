# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_29700e250e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29700e250e"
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
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l1_135d58562b_3 = _Cell(value_3)
        value_5 = local_t2p_l1_135d58562b_3
        return value_5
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
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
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
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "lt", "_lt", "../core/index.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "lte", "_lte", "../core/index.js", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "gt", "_gt", "../core/index.js", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "gte", "_gte", "../core/index.js", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_17()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "positive", "_positive", "../core/index.js", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_21()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "negative", "_negative", "../core/index.js", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_25()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "nonpositive", "_nonpositive", "../core/index.js", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_29()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "nonnegative", "_nonnegative", "../core/index.js", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_33()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "multipleOf", "_multipleOf", "../core/index.js", value_34, True)
        value_36 = _Cell(value_35)
        def value_37():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_37()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "maxSize", "_maxSize", "../core/index.js", value_38, True)
        value_40 = _Cell(value_39)
        def value_41():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_41()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_42 = value_41()
        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "minSize", "_minSize", "../core/index.js", value_42, True)
        value_44 = _Cell(value_43)
        def value_45():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_45()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_46 = value_45()
        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "size", "_size", "../core/index.js", value_46, True)
        value_48 = _Cell(value_47)
        def value_49():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_49()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_50 = value_49()
        value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "maxLength", "_maxLength", "../core/index.js", value_50, True)
        value_52 = _Cell(value_51)
        def value_53():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_53()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_54 = value_53()
        value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "minLength", "_minLength", "../core/index.js", value_54, True)
        value_56 = _Cell(value_55)
        def value_57():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_57()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_58 = value_57()
        value_59 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "length", "_length", "../core/index.js", value_58, True)
        value_60 = _Cell(value_59)
        def value_61():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_61()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_62 = value_61()
        value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "regex", "_regex", "../core/index.js", value_62, True)
        value_64 = _Cell(value_63)
        def value_65():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_65()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_66 = value_65()
        value_67 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "lowercase", "_lowercase", "../core/index.js", value_66, True)
        value_68 = _Cell(value_67)
        def value_69():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_69()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_70 = value_69()
        value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "uppercase", "_uppercase", "../core/index.js", value_70, True)
        value_72 = _Cell(value_71)
        def value_73():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_73()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_74 = value_73()
        value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "includes", "_includes", "../core/index.js", value_74, True)
        value_76 = _Cell(value_75)
        def value_77():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_77()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_78 = value_77()
        value_79 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "startsWith", "_startsWith", "../core/index.js", value_78, True)
        value_80 = _Cell(value_79)
        def value_81():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_81()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_82 = value_81()
        value_83 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "endsWith", "_endsWith", "../core/index.js", value_82, True)
        value_84 = _Cell(value_83)
        def value_85():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_85()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_86 = value_85()
        value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "property", "_property", "../core/index.js", value_86, True)
        value_88 = _Cell(value_87)
        def value_89():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_89()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_90 = value_89()
        value_91 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "properties", "_properties", "../core/index.js", value_90, True)
        value_92 = _Cell(value_91)
        def value_93():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_93()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_94 = value_93()
        value_95 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "mime", "_mime", "../core/index.js", value_94, True)
        value_96 = _Cell(value_95)
        def value_97():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_97()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_98 = value_97()
        value_99 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "overwrite", "_overwrite", "../core/index.js", value_98, True)
        value_100 = _Cell(value_99)
        def value_101():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_101()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_102 = value_101()
        value_103 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "normalize", "_normalize", "../core/index.js", value_102, True)
        value_104 = _Cell(value_103)
        def value_105():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_105()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_106 = value_105()
        value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "trim", "_trim", "../core/index.js", value_106, True)
        value_108 = _Cell(value_107)
        def value_109():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_109()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_110 = value_109()
        value_111 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "toLowerCase", "_toLowerCase", "../core/index.js", value_110, True)
        value_112 = _Cell(value_111)
        def value_113():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_113()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_114 = value_113()
        value_115 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "toUpperCase", "_toUpperCase", "../core/index.js", value_114, True)
        value_116 = _Cell(value_115)
        def value_117():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37(state)
            def clone():
                return value_117()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_98e243eb37), (state, ))
        value_118 = value_117()
        value_119 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "slugify", "_slugify", "../core/index.js", value_118, True)
        value_120 = _Cell(value_119)
        value_121 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36, value_40, value_44, value_48, value_52, value_56, value_60, value_64, value_68, value_72, value_76, value_80, value_84, value_88, value_92, value_96, value_100, value_104, value_108, value_112, value_116, value_120], 30)
        local_t2p_l2_2f5406a576_121 = _Cell(value_121)
        value_123 = local_t2p_l2_2f5406a576_121
        return value_123
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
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
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_9e93d13744(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e93d13744"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151 = False
def fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c4b4698155), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_29700e250e(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_29700e250e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_29700e250e), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_39709d3d23
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ad87b07d08), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b5fc2d2d0a), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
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
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_a0d5f02e12(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a0d5f02e12"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_54f67d9151(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
