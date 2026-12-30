# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e = False
def fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6d8b538c22
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "JSONSchemaGenerator", False, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l1_135d58562b_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_9dac087168(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9dac087168, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9dac087168), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l2_2f5406a576_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "JSONSchemaGenerator", value_11, value_12, True)
        local_t2p_l3_4724bf89c3_13 = value_13
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = local_t2p_l4_683efe3e44_16
        value_19 = local_t2p_l1_135d58562b_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_16196592aa(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_16196592aa, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_16196592aa), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_24, True)
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_18, "metadataRegistry", value_25, value_26, False, True)
        value_28 = local_t2p_l4_683efe3e44_16
        value_29 = local_t2p_l1_135d58562b_2
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_b21acd814a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b21acd814a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b21acd814a), (state, capture0,))
        value_34 = value_31(value_30)
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_34, True)
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_28, "target", value_35, value_36, False, True)
        value_38 = local_t2p_l4_683efe3e44_16
        value_39 = local_t2p_l1_135d58562b_2
        value_40 = _Cell(value_39)
        def value_41(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_1273d7a97d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _Cell(value_42)
                return value_41(value_43)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1273d7a97d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1273d7a97d), (state, capture0,))
        value_44 = value_41(value_40)
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_44, True)
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_38, "unrepresentable", value_45, value_46, False, True)
        value_48 = local_t2p_l4_683efe3e44_16
        value_49 = local_t2p_l1_135d58562b_2
        value_50 = _Cell(value_49)
        def value_51(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_d241df6ad8(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                return value_51(value_53)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d241df6ad8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d241df6ad8), (state, capture0,))
        value_54 = value_51(value_50)
        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_54, True)
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_48, "override", value_55, value_56, False, True)
        value_58 = local_t2p_l4_683efe3e44_16
        value_59 = local_t2p_l1_135d58562b_2
        value_60 = _Cell(value_59)
        def value_61(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_fc5a443325(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _Cell(value_62)
                return value_61(value_63)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fc5a443325, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fc5a443325), (state, capture0,))
        value_64 = value_61(value_60)
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_64, True)
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_58, "io", value_65, value_66, False, True)
        value_68 = local_t2p_l4_683efe3e44_16
        value_69 = local_t2p_l1_135d58562b_2
        value_70 = _Cell(value_69)
        def value_71(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_b1988d39d5(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_72 = capture0._value if not capture0._state else capture0.get()
                value_73 = _Cell(value_72)
                return value_71(value_73)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b1988d39d5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b1988d39d5), (state, capture0,))
        value_74 = value_71(value_70)
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_74, True)
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_68, "counter", value_75, value_76, False, True)
        value_78 = local_t2p_l4_683efe3e44_16
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_80 = local_t2p_l1_135d58562b_2
        value_81 = _Cell(value_80)
        def value_82(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_83 = capture0._value if not capture0._state else capture0.get()
                value_84 = _Cell(value_83)
                return value_82(value_84)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795), (state, capture0,))
        value_85 = value_82(value_81)
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_85, True)
        value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_78, "counter", value_79, value_86, False, True)
        value_88 = local_t2p_l4_683efe3e44_16
        value_89 = local_t2p_l1_135d58562b_2
        value_90 = _Cell(value_89)
        def value_91(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_d595334f5c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_92 = capture0._value if not capture0._state else capture0.get()
                value_93 = _Cell(value_92)
                return value_91(value_93)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d595334f5c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d595334f5c), (state, capture0,))
        value_94 = value_91(value_90)
        value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_94, True)
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_88, "seen", value_95, value_96, False, True)
        value_98 = local_t2p_l4_683efe3e44_16
        value_99 = local_t2p_l1_135d58562b_2
        value_100 = _Cell(value_99)
        def value_101(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_102 = capture0._value if not capture0._state else capture0.get()
                value_103 = _Cell(value_102)
                return value_101(value_103)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8), (state, capture0,))
        value_104 = value_101(value_100)
        value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "process", 1.0, value_104, True)
        value_106 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_98, "process", value_105, True)
        value_107 = local_t2p_l4_683efe3e44_16
        value_108 = local_t2p_l1_135d58562b_2
        value_109 = _Cell(value_108)
        def value_110(capture0):
            def invoke(argument1, argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_111 = capture0._value if not capture0._state else capture0.get()
                value_112 = _Cell(value_111)
                return value_110(value_112)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6), (state, capture0,))
        value_113 = value_110(value_109)
        value_114 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "emit", 2.0, value_113, True)
        value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_107, "emit", value_114, True)
        value_116 = local_t2p_l1_135d58562b_2
        value_117 = local_t2p_l3_4724bf89c3_13
        value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_116, value_117, True)
        value_119 = local_t2p_l3_4724bf89c3_13
        value_120 = value_119
        value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_120, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15, unit_0ff292b212bb, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l5_b0cb50bf84_5 = _Cell(value_5)
        value_7 = local_t2p_l5_b0cb50bf84_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_502380b40c = False
def fn____npm_cache_packages_e149b34141797f1bdf_502380b40c(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_502380b40c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_502380b40c, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_502380b40c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_502380b40c = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e = False
def fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ed0943c3a6(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ed0943c3a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ed0943c3a6), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "JSONSchemaGenerator", value_1, "JSONSchemaGenerator_695", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l6_67104717c4_6 = _Cell(value_6)
        value_8 = local_t2p_l6_67104717c4_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895 = False
def fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895 = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "allProcessors", "./json-schema-processors.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "extractDefs", "./to-json-schema.js", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "finalize", "./to-json-schema.js", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9(state)
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "initializeContext", "./to-json-schema.js", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9(state)
            def clone():
                return value_17()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "processSchema", "./to-json-schema.js", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_4, value_8, value_12, value_16, value_20], 5)
        local_t2p_l7_cf2c831fd4_21 = _Cell(value_21)
        value_23 = local_t2p_l7_cf2c831fd4_21
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc = False
def fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_54d802b4dc = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b3691b17e9 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2de8b3b60f = False
def fn____npm_cache_packages_e149b34141797f1bdf_2de8b3b60f(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2de8b3b60f"
    if not _by_value:
        local_t2p_l9_48b1474cb7_1 = local_t2p_l9_48b1474cb7_1._value if not local_t2p_l9_48b1474cb7_1._state else local_t2p_l9_48b1474cb7_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2de8b3b60f, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2de8b3b60f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2de8b3b60f = True
    try:
        value_3 = local_t2p_l9_48b1474cb7_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "metadataRegistry", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_16196592aa(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_16196592aa"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    try:
        value_4 = local_t2p_l10_bfb1783f2d_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l11_3de17e38ad_1
        value_7 = fn____npm_cache_packages_e149b34141797f1bdf_2de8b3b60f(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3a6bd14f44 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3a6bd14f44(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3a6bd14f44"
    if not _by_value:
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a6bd14f44, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a6bd14f44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a6bd14f44 = True
    try:
        value_3 = local_t2p_l14_1e0578a88a_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "target", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b21acd814a(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b21acd814a"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    try:
        value_4 = local_t2p_l15_c11a0aeb31_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l16_0ee134e0ea_1
        value_7 = fn____npm_cache_packages_e149b34141797f1bdf_3a6bd14f44(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b9b229aa31 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b9b229aa31(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b9b229aa31"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_1 = local_t2p_l19_4c1a73dcb3_1._value if not local_t2p_l19_4c1a73dcb3_1._state else local_t2p_l19_4c1a73dcb3_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9b229aa31, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9b229aa31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9b229aa31 = True
    try:
        value_3 = local_t2p_l19_4c1a73dcb3_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "unrepresentable", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1273d7a97d(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1273d7a97d"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
        local_t2p_l21_5df930dc86_1 = local_t2p_l21_5df930dc86_1._value if not local_t2p_l21_5df930dc86_1._state else local_t2p_l21_5df930dc86_1.get()
    try:
        value_4 = local_t2p_l20_414de710bd_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l21_5df930dc86_1
        value_7 = fn____npm_cache_packages_e149b34141797f1bdf_b9b229aa31(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_49d55ba072 = False
def fn____npm_cache_packages_e149b34141797f1bdf_49d55ba072(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49d55ba072"
    if not _by_value:
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49d55ba072, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49d55ba072:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49d55ba072 = True
    try:
        value_3 = local_t2p_l24_80c640f929_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "override", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_d241df6ad8(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d241df6ad8"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
    try:
        value_4 = local_t2p_l25_e68f9c066f_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l26_3953cfda15_1
        value_7 = fn____npm_cache_packages_e149b34141797f1bdf_49d55ba072(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bcb882f713 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bcb882f713(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bcb882f713"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcb882f713, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcb882f713:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcb882f713 = True
    try:
        value_3 = local_t2p_l29_4c5d1997b2_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "io", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_fc5a443325(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fc5a443325"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    try:
        value_4 = local_t2p_l30_f4b3324412_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l31_c45a39a612_1
        value_7 = fn____npm_cache_packages_e149b34141797f1bdf_bcb882f713(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_98f3b3b8bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_98f3b3b8bd(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_98f3b3b8bd"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_98f3b3b8bd, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_98f3b3b8bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_98f3b3b8bd = True
    try:
        value_3 = local_t2p_l34_ff37ecc8ca_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "counter", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b1988d39d5(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1988d39d5"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
    try:
        value_4 = local_t2p_l35_b2aa569bbd_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l36_817f2a98e4_1
        value_7 = fn____npm_cache_packages_e149b34141797f1bdf_98f3b3b8bd(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10090ee5da = False
def fn____npm_cache_packages_e149b34141797f1bdf_10090ee5da(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10090ee5da"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
        local_t2p_l40_8779ef86a9_2 = local_t2p_l40_8779ef86a9_2._value if not local_t2p_l40_8779ef86a9_2._state else local_t2p_l40_8779ef86a9_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10090ee5da, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10090ee5da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10090ee5da = True
    try:
        value_4 = local_t2p_l39_f5e4bdac94_1
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "ctx", True)
        local_t2p_l41_2e65edf862_5 = value_5
        value_7 = "counter"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l42_cf6373f4d7_8 = value_8
        value_10 = local_t2p_l40_8779ef86a9_2
        local_t2p_l43_afdf41e8b9_10 = value_10
        value_12 = local_t2p_l41_2e65edf862_5
        value_13 = local_t2p_l42_cf6373f4d7_8
        value_14 = local_t2p_l43_afdf41e8b9_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l43_afdf41e8b9_10
        value_17 = value_16
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l46_1d7e83e9bb_2 = local_t2p_l46_1d7e83e9bb_2._value if not local_t2p_l46_1d7e83e9bb_2._state else local_t2p_l46_1d7e83e9bb_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76b8b9795 = True
    try:
        value_4 = local_t2p_l44_98e87f3811_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l45_43479e4ff3_1
        value_7 = local_t2p_l46_1d7e83e9bb_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn____npm_cache_packages_e149b34141797f1bdf_10090ee5da(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2b186c55 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f2b186c55(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f2b186c55"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2b186c55, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2b186c55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f2b186c55 = True
    try:
        value_3 = local_t2p_l48_6e13c3f6c3_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "seen", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_d595334f5c(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d595334f5c"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
        local_t2p_l50_a93244f920_1 = local_t2p_l50_a93244f920_1._value if not local_t2p_l50_a93244f920_1._state else local_t2p_l50_a93244f920_1.get()
    try:
        value_4 = local_t2p_l49_dfa465f779_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l50_a93244f920_1
        value_7 = fn____npm_cache_packages_e149b34141797f1bdf_1f2b186c55(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c5c0f125c9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c5c0f125c9(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c5c0f125c9"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l54_0591951947_2 = local_t2p_l54_0591951947_2._value if not local_t2p_l54_0591951947_2._state else local_t2p_l54_0591951947_2.get()
        local_t2p_l55_88de113ff7_3 = local_t2p_l55_88de113ff7_3._value if not local_t2p_l55_88de113ff7_3._state else local_t2p_l55_88de113ff7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5c0f125c9, unit_1cd8e40752bf, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5c0f125c9:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5c0f125c9 = True
    try:
        value_5 = local_t2p_l55_88de113ff7_3
        local_t2p_l56_3eec12e389_5 = value_5
        value_7 = local_t2p_l56_3eec12e389_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l57_b6d032597d_11 = value_11
            value_13 = local_t2p_l57_b6d032597d_11
            value_14 = _Vector([], 0)
            local_t2p_l58_6c79e4146d_14 = _Cell(value_14)
            value_16 = local_t2p_l58_6c79e4146d_14
            value_17 = value_16
            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_17, True)
            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "path", value_18, True)
            value_20 = local_t2p_l57_b6d032597d_11
            value_21 = _Vector([], 0)
            local_t2p_l59_1390630493_21 = _Cell(value_21)
            value_23 = local_t2p_l59_1390630493_21
            value_24 = value_23
            value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_24, True)
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "schemaPath", value_25, True)
            value_27 = local_t2p_l57_b6d032597d_11
            value_28 = value_27
            value_10 = value_28
        else:
            value_29 = local_t2p_l56_3eec12e389_5
            value_10 = value_29
        value_30 = value_10
        local_t2p_l60_9f8a8b22eb_30 = value_30
        value_32 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, "processSchema", "processSchema", True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l54_0591951947_2
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l53_5fc9cb59f5_1
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "ctx", True)
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l60_9f8a8b22eb_30
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_36, value_39, value_41], 3)
        local_t2p_l61_2f58a2b6a6_42 = _Cell(value_42)
        value_44 = local_t2p_l61_2f58a2b6a6_42
        value_45 = value_44
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_45, "processSchema", True, True)
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
        local_t2p_l63_db453540ac_1 = local_t2p_l63_db453540ac_1._value if not local_t2p_l63_db453540ac_1._state else local_t2p_l63_db453540ac_1.get()
        local_t2p_l64_adcd6ff785_2 = local_t2p_l64_adcd6ff785_2._value if not local_t2p_l64_adcd6ff785_2._state else local_t2p_l64_adcd6ff785_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_619d58fdc8 = True
    try:
        value_4 = local_t2p_l62_b3013a9588_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l63_db453540ac_1
        value_7 = local_t2p_l64_adcd6ff785_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l64_adcd6ff785_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = fn____npm_cache_packages_e149b34141797f1bdf_c5c0f125c9(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e19135ab6a = False
def fn____npm_cache_packages_e149b34141797f1bdf_e19135ab6a(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e19135ab6a"
    if not _by_value:
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
        local_t2p_l67_c324e1f797_2 = local_t2p_l67_c324e1f797_2._value if not local_t2p_l67_c324e1f797_2._state else local_t2p_l67_c324e1f797_2.get()
        local_t2p_l68_7c1e8a52bd_3 = local_t2p_l68_7c1e8a52bd_3._value if not local_t2p_l68_7c1e8a52bd_3._state else local_t2p_l68_7c1e8a52bd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e19135ab6a, unit_1cd8e40752bf, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e19135ab6a:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e19135ab6a = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l69_b7c6e616fa_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_", False, True)
        local_t2p_l70_df915044d4_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "plainResult", False, True)
        local_t2p_l71_410ee583b3_9 = value_9
        value_11 = local_t2p_l68_7c1e8a52bd_3
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = local_t2p_l68_7c1e8a52bd_3
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "cycles", True)
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
            if value_15:
                value_16 = local_t2p_l66_5e235f308e_1
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "ctx", True)
                local_t2p_l72_8a8b358134_17 = value_17
                value_19 = "cycles"
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                local_t2p_l73_0c46b7f83c_20 = value_20
                value_22 = local_t2p_l68_7c1e8a52bd_3
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "cycles", True)
                local_t2p_l74_dfd2936577_23 = value_23
                value_25 = local_t2p_l72_8a8b358134_17
                value_26 = local_t2p_l73_0c46b7f83c_20
                value_27 = local_t2p_l74_dfd2936577_23
                value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_25, value_26, value_27, True, True)
                value_29 = local_t2p_l74_dfd2936577_23
                value_30 = value_29
                value_31 = value_30
            else:
                pass
            value_32 = local_t2p_l68_7c1e8a52bd_3
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "reused", True)
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
            if value_34:
                value_35 = local_t2p_l66_5e235f308e_1
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "ctx", True)
                local_t2p_l75_8904cfc5f1_36 = value_36
                value_38 = "reused"
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                local_t2p_l76_7abea40ec6_39 = value_39
                value_41 = local_t2p_l68_7c1e8a52bd_3
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "reused", True)
                local_t2p_l77_93acd82ba8_42 = value_42
                value_44 = local_t2p_l75_8904cfc5f1_36
                value_45 = local_t2p_l76_7abea40ec6_39
                value_46 = local_t2p_l77_93acd82ba8_42
                value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_44, value_45, value_46, True, True)
                value_48 = local_t2p_l77_93acd82ba8_42
                value_49 = value_48
                value_50 = value_49
            else:
                pass
            value_51 = local_t2p_l68_7c1e8a52bd_3
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "external", True)
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
            if value_53:
                value_54 = local_t2p_l66_5e235f308e_1
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "ctx", True)
                local_t2p_l78_74f2c69a00_55 = value_55
                value_57 = "external"
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                local_t2p_l79_e582939d8a_58 = value_58
                value_60 = local_t2p_l68_7c1e8a52bd_3
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "external", True)
                local_t2p_l80_57d75c6e32_61 = value_61
                value_63 = local_t2p_l78_74f2c69a00_55
                value_64 = local_t2p_l79_e582939d8a_58
                value_65 = local_t2p_l80_57d75c6e32_61
                value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_63, value_64, value_65, True, True)
                value_67 = local_t2p_l80_57d75c6e32_61
                value_68 = value_67
                value_69 = value_68
            else:
                pass
        else:
            pass
        value_70 = local_t2p_l66_5e235f308e_1
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "ctx", True)
        local_t2p_l81_ac80d6242e_71 = value_71
        value_73 = "sharedDefsExtractedFor"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        local_t2p_l82_620cd159b2_74 = value_74
        value_76 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l83_8862fa430a_76 = value_76
        value_78 = local_t2p_l81_ac80d6242e_71
        value_79 = local_t2p_l82_620cd159b2_74
        value_80 = local_t2p_l83_8862fa430a_76
        value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_78, value_79, value_80, True, True)
        value_82 = local_t2p_l83_8862fa430a_76
        value_83 = value_82
        value_84 = value_83
        value_85 = local_t2p_l66_5e235f308e_1
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "ctx", True)
        local_t2p_l84_b80febd6a6_86 = value_86
        value_88 = "sharedEmitDoneFor"
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
        local_t2p_l85_d19e62c43f_89 = value_89
        value_91 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l86_e42fdd540d_91 = value_91
        value_93 = local_t2p_l84_b80febd6a6_86
        value_94 = local_t2p_l85_d19e62c43f_89
        value_95 = local_t2p_l86_e42fdd540d_91
        value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_93, value_94, value_95, True, True)
        value_97 = local_t2p_l86_e42fdd540d_91
        value_98 = value_97
        value_99 = value_98
        value_100 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_100 = value_100._value if not value_100._state else value_100.get()
        value_101 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_100, "extractDefs", "extractDefs", True)
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_103 = local_t2p_l66_5e235f308e_1
        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "ctx", True)
        value_105 = _Cell(value_104)
        value_106 = local_t2p_l67_c324e1f797_2
        value_107 = _Cell(value_106)
        value_108 = _Vector([value_105, value_107], 2)
        local_t2p_l87_b8501ed3b0_108 = _Cell(value_108)
        value_110 = local_t2p_l87_b8501ed3b0_108
        value_111 = value_110
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_101, value_102, value_111, "extractDefs", True, True)
        value_113 = local_t2p_l69_b7c6e616fa_5
        value_114 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_114 = value_114._value if not value_114._state else value_114.get()
        value_115 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_114, "finalize", "finalize", True)
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_117 = local_t2p_l66_5e235f308e_1
        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "ctx", True)
        value_119 = _Cell(value_118)
        value_120 = local_t2p_l67_c324e1f797_2
        value_121 = _Cell(value_120)
        value_122 = _Vector([value_119, value_121], 2)
        local_t2p_l88_53a4f681e3_122 = _Cell(value_122)
        value_124 = local_t2p_l88_53a4f681e3_122
        value_125 = value_124
        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_115, value_116, value_125, "finalize", True, True)
        value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_113, value_126, True)
        value_128 = local_t2p_l69_b7c6e616fa_5
        value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128, True)
        value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_129, True)
        local_t2p_l89_8ab40717a2_130 = value_130
        value_132 = local_t2p_l70_df915044d4_7
        value_133 = local_t2p_l89_8ab40717a2_130
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "~standard", True)
        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_134, True)
        value_136 = local_t2p_l71_410ee583b3_9
        value_137 = local_t2p_l89_8ab40717a2_130
        value_138 = "~standard"
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = _Cell(value_139)
        value_141 = _Vector([value_140], 1)
        local_t2p_l90_7eadb0def4_141 = _Cell(value_141)
        value_143 = local_t2p_l90_7eadb0def4_141
        value_144 = value_143
        value_145 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf(state, value_137, value_144, True)
        value_146 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_145, True)
        value_147 = local_t2p_l71_410ee583b3_9
        value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
        return value_148
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_149
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6"
    if not _by_value:
        local_t2p_l91_73f9084c56_0 = local_t2p_l91_73f9084c56_0._value if not local_t2p_l91_73f9084c56_0._state else local_t2p_l91_73f9084c56_0.get()
        local_t2p_l92_887e886a3b_1 = local_t2p_l92_887e886a3b_1._value if not local_t2p_l92_887e886a3b_1._state else local_t2p_l92_887e886a3b_1.get()
        local_t2p_l93_bae8f70828_2 = local_t2p_l93_bae8f70828_2._value if not local_t2p_l93_bae8f70828_2._state else local_t2p_l93_bae8f70828_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74c11483a6 = True
    try:
        value_4 = local_t2p_l91_73f9084c56_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l92_887e886a3b_1
        value_7 = local_t2p_l93_bae8f70828_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l93_bae8f70828_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = fn____npm_cache_packages_e149b34141797f1bdf_e19135ab6a(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_628055df3e = False
def fn____npm_cache_packages_e149b34141797f1bdf_628055df3e(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_628055df3e"
    if not _by_value:
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
        local_t2p_l96_15cb31a92e_2 = local_t2p_l96_15cb31a92e_2._value if not local_t2p_l96_15cb31a92e_2._state else local_t2p_l96_15cb31a92e_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_628055df3e, unit_0ff292b212bb, unit_1cd8e40752bf, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_628055df3e:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_628055df3e = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "normalizedTarget", True, True)
        local_t2p_l98_fb80d8a83a_5 = value_5
        value_7 = local_t2p_l98_fb80d8a83a_5
        value_8 = local_t2p_l96_15cb31a92e_2
        local_t2p_l99_92f082e013_8 = value_8
        value_10 = local_t2p_l99_92f082e013_8
        value_11 = value_10.tag
        value_12 = value_11 == 0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l99_92f082e013_8
            value_15 = value_14.tag
            value_16 = value_15 == 1
            value_13 = value_16
        if value_13:
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_17 = value_18
        else:
            value_19 = local_t2p_l99_92f082e013_8
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "target", True)
            value_17 = value_20
        value_21 = value_17
        local_t2p_l100_b145b592de_21 = value_21
        value_23 = local_t2p_l100_b145b592de_21
        value_24 = value_23.tag
        value_25 = value_24 == 0
        value_26 = value_25
        if not value_25:
            value_27 = local_t2p_l100_b145b592de_21
            value_28 = value_27.tag
            value_29 = value_28 == 1
            value_26 = value_29
        if value_26:
            value_31 = "draft-2020-12"
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            value_30 = value_32
        else:
            value_33 = local_t2p_l100_b145b592de_21
            value_30 = value_33
        value_34 = value_30
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_34, True)
        value_36 = local_t2p_l98_fb80d8a83a_5
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = "draft-4"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_37, value_39, True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_44 = "draft-04"
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            local_t2p_l101_11840e347f_45 = value_45
            value_47 = local_t2p_l98_fb80d8a83a_5
            value_48 = local_t2p_l101_11840e347f_45
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_47, value_48, True)
            value_50 = local_t2p_l101_11840e347f_45
            value_51 = value_50
            value_52 = value_51
        else:
            pass
        value_53 = local_t2p_l98_fb80d8a83a_5
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        value_55 = "draft-7"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_54, value_56, True)
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        if value_60:
            value_61 = "draft-07"
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
            local_t2p_l102_cfdbf1cea5_62 = value_62
            value_64 = local_t2p_l98_fb80d8a83a_5
            value_65 = local_t2p_l102_cfdbf1cea5_62
            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_65, True)
            value_67 = local_t2p_l102_cfdbf1cea5_62
            value_68 = value_67
            value_69 = value_68
        else:
            pass
        value_70 = local_t2p_l95_83189293b8_1
        local_t2p_l103_c6600a5705_70 = value_70
        value_72 = "ctx"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        local_t2p_l104_7e36effbcb_73 = value_73
        value_75 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_75, "initializeContext", "initializeContext", True)
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l105_94afa48e74_78 = value_78
        value_80 = local_t2p_l105_94afa48e74_78
        value_81 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f
        value_81 = value_81._value if not value_81._state else value_81.get()
        value_82 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_81, "allProcessors", "allProcessors", True)
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_80, "processors", value_82, True)
        value_84 = local_t2p_l105_94afa48e74_78
        value_85 = local_t2p_l98_fb80d8a83a_5
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_84, "target", value_86, True)
        value_88 = local_t2p_l105_94afa48e74_78
        value_89 = local_t2p_l96_15cb31a92e_2
        local_t2p_l106_ce297db04e_89 = value_89
        value_91 = local_t2p_l106_ce297db04e_89
        value_92 = value_91.tag
        value_93 = value_92 == 0
        value_94 = value_93
        if not value_93:
            value_95 = local_t2p_l106_ce297db04e_89
            value_96 = value_95.tag
            value_97 = value_96 == 1
            value_94 = value_97
        if value_94:
            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_98 = value_99
        else:
            value_100 = local_t2p_l106_ce297db04e_89
            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, "metadata", True)
            value_98 = value_101
        value_102 = value_98
        local_t2p_l107_4e12ac27c8_102 = value_102
        value_104 = local_t2p_l107_4e12ac27c8_102
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104, True)
        if value_105:
            value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l108_d9cd7b3475_107 = value_107
            value_109 = local_t2p_l108_d9cd7b3475_107
            value_110 = local_t2p_l96_15cb31a92e_2
            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "metadata", True)
            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_109, "metadata", value_111, True)
            value_113 = local_t2p_l108_d9cd7b3475_107
            value_114 = value_113
            value_106 = value_114
        else:
            value_115 = local_t2p_l107_4e12ac27c8_102
            value_106 = value_115
        value_116 = value_106
        value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_88, value_116, True)
        value_118 = local_t2p_l105_94afa48e74_78
        value_119 = local_t2p_l96_15cb31a92e_2
        local_t2p_l109_9cb708f1bd_119 = value_119
        value_121 = local_t2p_l109_9cb708f1bd_119
        value_122 = value_121.tag
        value_123 = value_122 == 0
        value_124 = value_123
        if not value_123:
            value_125 = local_t2p_l109_9cb708f1bd_119
            value_126 = value_125.tag
            value_127 = value_126 == 1
            value_124 = value_127
        if value_124:
            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_128 = value_129
        else:
            value_130 = local_t2p_l109_9cb708f1bd_119
            value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, "unrepresentable", True)
            value_128 = value_131
        value_132 = value_128
        local_t2p_l110_ea352cdc7a_132 = value_132
        value_134 = local_t2p_l110_ea352cdc7a_132
        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134, True)
        if value_135:
            value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l111_90fcc95819_137 = value_137
            value_139 = local_t2p_l111_90fcc95819_137
            value_140 = local_t2p_l96_15cb31a92e_2
            value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, "unrepresentable", True)
            value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_139, "unrepresentable", value_141, True)
            value_143 = local_t2p_l111_90fcc95819_137
            value_144 = value_143
            value_136 = value_144
        else:
            value_145 = local_t2p_l110_ea352cdc7a_132
            value_136 = value_145
        value_146 = value_136
        value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_118, value_146, True)
        value_148 = local_t2p_l105_94afa48e74_78
        value_149 = local_t2p_l96_15cb31a92e_2
        local_t2p_l112_d2555c70f0_149 = value_149
        value_151 = local_t2p_l112_d2555c70f0_149
        value_152 = value_151.tag
        value_153 = value_152 == 0
        value_154 = value_153
        if not value_153:
            value_155 = local_t2p_l112_d2555c70f0_149
            value_156 = value_155.tag
            value_157 = value_156 == 1
            value_154 = value_157
        if value_154:
            value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_158 = value_159
        else:
            value_160 = local_t2p_l112_d2555c70f0_149
            value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_160, "override", True)
            value_158 = value_161
        value_162 = value_158
        local_t2p_l113_2af19f2002_162 = value_162
        value_164 = local_t2p_l113_2af19f2002_162
        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_164, True)
        if value_165:
            value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l114_c1b047f1d0_167 = value_167
            value_169 = local_t2p_l114_c1b047f1d0_167
            value_170 = local_t2p_l96_15cb31a92e_2
            value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_170, "override", True)
            value_172 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_169, "override", value_171, True)
            value_173 = local_t2p_l114_c1b047f1d0_167
            value_174 = value_173
            value_166 = value_174
        else:
            value_175 = local_t2p_l113_2af19f2002_162
            value_166 = value_175
        value_176 = value_166
        value_177 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_148, value_176, True)
        value_178 = local_t2p_l105_94afa48e74_78
        value_179 = local_t2p_l96_15cb31a92e_2
        local_t2p_l115_7d3eede67d_179 = value_179
        value_181 = local_t2p_l115_7d3eede67d_179
        value_182 = value_181.tag
        value_183 = value_182 == 0
        value_184 = value_183
        if not value_183:
            value_185 = local_t2p_l115_7d3eede67d_179
            value_186 = value_185.tag
            value_187 = value_186 == 1
            value_184 = value_187
        if value_184:
            value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_188 = value_189
        else:
            value_190 = local_t2p_l115_7d3eede67d_179
            value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, "io", True)
            value_188 = value_191
        value_192 = value_188
        local_t2p_l116_1b5eaeac14_192 = value_192
        value_194 = local_t2p_l116_1b5eaeac14_192
        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_194, True)
        if value_195:
            value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l117_eddef7ff3e_197 = value_197
            value_199 = local_t2p_l117_eddef7ff3e_197
            value_200 = local_t2p_l96_15cb31a92e_2
            value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_200, "io", True)
            value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_199, "io", value_201, True)
            value_203 = local_t2p_l117_eddef7ff3e_197
            value_204 = value_203
            value_196 = value_204
        else:
            value_205 = local_t2p_l116_1b5eaeac14_192
            value_196 = value_205
        value_206 = value_196
        value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_178, value_206, True)
        value_208 = local_t2p_l105_94afa48e74_78
        value_209 = value_208
        value_210 = _Cell(value_209)
        value_211 = _Vector([value_210], 1)
        local_t2p_l118_0f6ac37989_211 = _Cell(value_211)
        value_213 = local_t2p_l118_0f6ac37989_211
        value_214 = value_213
        value_215 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_76, value_77, value_214, "initializeContext", True, True)
        local_t2p_l119_ee62bc8e3f_215 = value_215
        value_217 = local_t2p_l103_c6600a5705_70
        value_218 = local_t2p_l104_7e36effbcb_73
        value_219 = local_t2p_l119_ee62bc8e3f_215
        value_220 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_217, value_218, value_219, True, True)
        value_221 = local_t2p_l119_ee62bc8e3f_215
        value_222 = value_221
        value_223 = value_222
        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_224
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9dac087168 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9dac087168(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9dac087168"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
        local_t2p_l121_e79894b9e9_1 = local_t2p_l121_e79894b9e9_1._value if not local_t2p_l121_e79894b9e9_1._state else local_t2p_l121_e79894b9e9_1.get()
        local_t2p_l122_6062ad4e09_2 = local_t2p_l122_6062ad4e09_2._value if not local_t2p_l122_6062ad4e09_2._state else local_t2p_l122_6062ad4e09_2.get()
        local_t2p_l123_b768544202_3 = local_t2p_l123_b768544202_3._value if not local_t2p_l123_b768544202_3._state else local_t2p_l123_b768544202_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dac087168, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dac087168:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dac087168 = True
    try:
        value_5 = local_t2p_l120_83e9545801_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l121_e79894b9e9_1
        value_8 = local_t2p_l122_6062ad4e09_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l123_b768544202_3
        value_11 = _Cell(value_10)
        value_12 = fn____npm_cache_packages_e149b34141797f1bdf_628055df3e(state, value_6, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b8e967ae77(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b8e967ae77"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_ed0943c3a6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed0943c3a6"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6d8b538c22
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a19197ed69 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a19197ed69(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a19197ed69"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a19197ed69, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a19197ed69:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a19197ed69 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c4f5a86d15), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_31ab3a984e), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_656c2a9411
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_525a5cc19e), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_54f3c6c895), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_70bcfff718 = False
def fn____npm_cache_packages_e149b34141797f1bdf_70bcfff718(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_70bcfff718"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_70bcfff718, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_70bcfff718:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_70bcfff718 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "JSONSchemaGenerator", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b94ec4f318 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b94ec4f318(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b94ec4f318"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94ec4f318, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94ec4f318:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94ec4f318 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_90b800074d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90b800074d"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_a19197ed69(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
