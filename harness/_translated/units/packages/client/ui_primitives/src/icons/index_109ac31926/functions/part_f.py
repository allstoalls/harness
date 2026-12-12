# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__121cdf9cc7 = False
def fn_packages_client_ui_primitives_src_icons__121cdf9cc7(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_icons__121cdf9cc7"
    global _linked_fn_packages_client_ui_primitives_src_icons__121cdf9cc7, unit_160d15c33710, unit_232313f05355, unit_2d850822fe1e, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_efc8b2d32c4d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__121cdf9cc7:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_3 as unit_160d15c33710
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_0 as unit_2d850822fe1e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__121cdf9cc7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_packages_client_ui_primitives_src_icons__e292df6d99.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = "M6.80132 2.14853C7.70663 1.80917 8.70422 1.80919 9.60952 2.14859L14.1296 3.84317V7.11961C14.1296 11.6089 10.7615 13.5975 8.20543 14.5779C5.64931 13.5975 2.28052 11.6089 2.28052 7.11961V3.84317L6.80132 2.14853Z"
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3,))
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_packages_client_ui_primitives_src_icons__4a55134aab.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("productIcon")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(2.0)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(True)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(True)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_15()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_9, value_10, value_11, value_12, value_13, value_14, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = "layers-outline"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_22,))
                        value_24 = _Cell(value_23)
                        value_25 = "regular"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_25,))
                        value_27 = _Cell(value_26)
                        value_28 = _Vector([value_24, value_27], 2)
                        local_t2p_l16605_3e1138604d_28 = _roots.bind(_Cell(value_28))
                    finally:
                        _roots.heap.poll()
                    value_30 = _roots.keep(local_t2p_l16605_3e1138604d_28)
                    value_31 = _roots.keep(value_30)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("productIcon")
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(True)
                _roots.operands[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_19, value_21, value_32, value_33, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_8, value_36)
            with _roots.heap.statement_context:
                value_38 = state.global_packages_client_ui_primitives_src_icons__c34acc7fd9.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("productIcon")
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(2.0)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("")
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(True)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(True)
                _roots.operands[-1].append(value_45)
                def value_46():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_46()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_47 = _roots.keep(value_46())
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_40, value_41, value_42, value_43, value_44, value_45, value_48)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                with _roots.heap.scope_context:
                    try:
                        value_53 = "layers-outline"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_53,))
                        value_55 = _Cell(value_54)
                        value_56 = "medium"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_56,))
                        value_58 = _Cell(value_57)
                        value_59 = _Vector([value_55, value_58], 2)
                        local_t2p_l16606_cb5095f590_59 = _roots.bind(_Cell(value_59))
                    finally:
                        _roots.heap.poll()
                    value_61 = _roots.keep(local_t2p_l16606_cb5095f590_59)
                    value_62 = _roots.keep(value_61)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell("productIcon")
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(True)
                _roots.operands[-1].append(value_65)
                value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_50, value_52, value_63, value_64, value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_39, value_67)
            with _roots.heap.statement_context:
                value_69 = state.global_packages_client_ui_primitives_src_icons__553e20d90c.get()
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_71)
                value_72 = _Cell("productIcon")
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(2.0)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell("")
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(True)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(True)
                _roots.operands[-1].append(value_76)
                def value_77():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_77()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_71, value_72, value_73, value_74, value_75, value_76, value_79)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                with _roots.heap.scope_context:
                    try:
                        value_84 = "new-chat-outline"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_84,))
                        value_86 = _Cell(value_85)
                        value_87 = "regular"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_87,))
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_86, value_89], 2)
                        local_t2p_l16607_af128ea1a1_90 = _roots.bind(_Cell(value_90))
                    finally:
                        _roots.heap.poll()
                    value_92 = _roots.keep(local_t2p_l16607_af128ea1a1_90)
                    value_93 = _roots.keep(value_92)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell("productIcon")
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(True)
                _roots.operands[-1].append(value_96)
                value_97 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_81, value_83, value_94, value_95, value_96)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_70, value_98)
            with _roots.heap.statement_context:
                value_100 = state.global_packages_client_ui_primitives_src_icons__2da0299459.get()
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_102)
                value_103 = _Cell("productIcon")
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(2.0)
                _roots.operands[-1].append(value_104)
                value_105 = _Cell("")
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(True)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(True)
                _roots.operands[-1].append(value_107)
                def value_108():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_108()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_109 = _roots.keep(value_108())
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_102, value_103, value_104, value_105, value_106, value_107, value_110)
                _roots.operands[-1].append(value_111)
                value_112 = _Cell(value_111)
                _roots.operands[-1].append(value_112)
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_113)
                value_114 = _Cell(value_113)
                _roots.operands[-1].append(value_114)
                with _roots.heap.scope_context:
                    try:
                        value_115 = "new-chat-outline"
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_115,))
                        value_117 = _Cell(value_116)
                        value_118 = "medium"
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_118,))
                        value_120 = _Cell(value_119)
                        value_121 = _Vector([value_117, value_120], 2)
                        local_t2p_l16608_21f2294f9a_121 = _roots.bind(_Cell(value_121))
                    finally:
                        _roots.heap.poll()
                    value_123 = _roots.keep(local_t2p_l16608_21f2294f9a_121)
                    value_124 = _roots.keep(value_123)
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                value_126 = _Cell("productIcon")
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(True)
                _roots.operands[-1].append(value_127)
                value_128 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_112, value_114, value_125, value_126, value_127)
                _roots.operands[-1].append(value_128)
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_101, value_129)
            with _roots.heap.statement_context:
                value_131 = state.global_packages_client_ui_primitives_src_icons__20d351d994.get()
                _roots.operands[-1].append(value_131)
                value_132 = _Cell(value_131)
                _roots.operands[-1].append(value_132)
                value_133 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_133)
                value_134 = _Cell("productIcon")
                _roots.operands[-1].append(value_134)
                value_135 = _Cell(2.0)
                _roots.operands[-1].append(value_135)
                value_136 = _Cell("")
                _roots.operands[-1].append(value_136)
                value_137 = _Cell(True)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell(True)
                _roots.operands[-1].append(value_138)
                def value_139():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_139()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_140 = _roots.keep(value_139())
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_133, value_134, value_135, value_136, value_137, value_138, value_141)
                _roots.operands[-1].append(value_142)
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_144)
                value_145 = _Cell(value_144)
                _roots.operands[-1].append(value_145)
                with _roots.heap.scope_context:
                    try:
                        value_146 = "search-outline"
                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_146,))
                        value_148 = _Cell(value_147)
                        value_149 = "regular"
                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_149,))
                        value_151 = _Cell(value_150)
                        value_152 = _Vector([value_148, value_151], 2)
                        local_t2p_l16609_5ac159cad1_152 = _roots.bind(_Cell(value_152))
                    finally:
                        _roots.heap.poll()
                    value_154 = _roots.keep(local_t2p_l16609_5ac159cad1_152)
                    value_155 = _roots.keep(value_154)
                value_156 = _Cell(value_155)
                _roots.operands[-1].append(value_156)
                value_157 = _Cell("productIcon")
                _roots.operands[-1].append(value_157)
                value_158 = _Cell(True)
                _roots.operands[-1].append(value_158)
                value_159 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_143, value_145, value_156, value_157, value_158)
                _roots.operands[-1].append(value_159)
                value_160 = _Cell(value_159)
                _roots.operands[-1].append(value_160)
                value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_132, value_160)
            with _roots.heap.statement_context:
                value_162 = state.global_packages_client_ui_primitives_src_icons__d8e60ffc60.get()
                _roots.operands[-1].append(value_162)
                value_163 = _Cell(value_162)
                _roots.operands[-1].append(value_163)
                value_164 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_164)
                value_165 = _Cell("productIcon")
                _roots.operands[-1].append(value_165)
                value_166 = _Cell(2.0)
                _roots.operands[-1].append(value_166)
                value_167 = _Cell("")
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(True)
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(True)
                _roots.operands[-1].append(value_169)
                def value_170():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_170()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_171 = _roots.keep(value_170())
                value_172 = _Cell(value_171)
                _roots.operands[-1].append(value_172)
                value_173 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_164, value_165, value_166, value_167, value_168, value_169, value_172)
                _roots.operands[-1].append(value_173)
                value_174 = _Cell(value_173)
                _roots.operands[-1].append(value_174)
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_175)
                value_176 = _Cell(value_175)
                _roots.operands[-1].append(value_176)
                with _roots.heap.scope_context:
                    try:
                        value_177 = "search-outline"
                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_177,))
                        value_179 = _Cell(value_178)
                        value_180 = "medium"
                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_180,))
                        value_182 = _Cell(value_181)
                        value_183 = _Vector([value_179, value_182], 2)
                        local_t2p_l16610_06bcb4b597_183 = _roots.bind(_Cell(value_183))
                    finally:
                        _roots.heap.poll()
                    value_185 = _roots.keep(local_t2p_l16610_06bcb4b597_183)
                    value_186 = _roots.keep(value_185)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = _Cell("productIcon")
                _roots.operands[-1].append(value_188)
                value_189 = _Cell(True)
                _roots.operands[-1].append(value_189)
                value_190 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_174, value_176, value_187, value_188, value_189)
                _roots.operands[-1].append(value_190)
                value_191 = _Cell(value_190)
                _roots.operands[-1].append(value_191)
                value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_163, value_191)
            with _roots.heap.statement_context:
                value_193 = state.global_packages_client_ui_primitives_src_icons__5fb8c4aa1e.get()
                _roots.operands[-1].append(value_193)
                value_194 = _Cell(value_193)
                _roots.operands[-1].append(value_194)
                value_195 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_195)
                value_196 = _Cell("productIcon")
                _roots.operands[-1].append(value_196)
                value_197 = _Cell(2.0)
                _roots.operands[-1].append(value_197)
                value_198 = _Cell("")
                _roots.operands[-1].append(value_198)
                value_199 = _Cell(True)
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(True)
                _roots.operands[-1].append(value_200)
                def value_201():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_201()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_202 = _roots.keep(value_201())
                value_203 = _Cell(value_202)
                _roots.operands[-1].append(value_203)
                value_204 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_195, value_196, value_197, value_198, value_199, value_200, value_203)
                _roots.operands[-1].append(value_204)
                value_205 = _Cell(value_204)
                _roots.operands[-1].append(value_205)
                value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_206)
                value_207 = _Cell(value_206)
                _roots.operands[-1].append(value_207)
                with _roots.heap.scope_context:
                    try:
                        value_208 = "globe-outline"
                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_208,))
                        value_210 = _Cell(value_209)
                        value_211 = "regular"
                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_211,))
                        value_213 = _Cell(value_212)
                        value_214 = _Vector([value_210, value_213], 2)
                        local_t2p_l16611_29df4d52f5_214 = _roots.bind(_Cell(value_214))
                    finally:
                        _roots.heap.poll()
                    value_216 = _roots.keep(local_t2p_l16611_29df4d52f5_214)
                    value_217 = _roots.keep(value_216)
                value_218 = _Cell(value_217)
                _roots.operands[-1].append(value_218)
                value_219 = _Cell("productIcon")
                _roots.operands[-1].append(value_219)
                value_220 = _Cell(True)
                _roots.operands[-1].append(value_220)
                value_221 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_205, value_207, value_218, value_219, value_220)
                _roots.operands[-1].append(value_221)
                value_222 = _Cell(value_221)
                _roots.operands[-1].append(value_222)
                value_223 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_194, value_222)
            with _roots.heap.statement_context:
                value_224 = state.global_packages_client_ui_primitives_src_icons__af1ddb3dc8.get()
                _roots.operands[-1].append(value_224)
                value_225 = _Cell(value_224)
                _roots.operands[-1].append(value_225)
                value_226 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_226)
                value_227 = _Cell("productIcon")
                _roots.operands[-1].append(value_227)
                value_228 = _Cell(2.0)
                _roots.operands[-1].append(value_228)
                value_229 = _Cell("")
                _roots.operands[-1].append(value_229)
                value_230 = _Cell(True)
                _roots.operands[-1].append(value_230)
                value_231 = _Cell(True)
                _roots.operands[-1].append(value_231)
                def value_232():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_232()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_233 = _roots.keep(value_232())
                value_234 = _Cell(value_233)
                _roots.operands[-1].append(value_234)
                value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_226, value_227, value_228, value_229, value_230, value_231, value_234)
                _roots.operands[-1].append(value_235)
                value_236 = _Cell(value_235)
                _roots.operands[-1].append(value_236)
                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_237)
                value_238 = _Cell(value_237)
                _roots.operands[-1].append(value_238)
                with _roots.heap.scope_context:
                    try:
                        value_239 = "globe-outline"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_239,))
                        value_241 = _Cell(value_240)
                        value_242 = "medium"
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_242,))
                        value_244 = _Cell(value_243)
                        value_245 = _Vector([value_241, value_244], 2)
                        local_t2p_l16612_e59a024115_245 = _roots.bind(_Cell(value_245))
                    finally:
                        _roots.heap.poll()
                    value_247 = _roots.keep(local_t2p_l16612_e59a024115_245)
                    value_248 = _roots.keep(value_247)
                value_249 = _Cell(value_248)
                _roots.operands[-1].append(value_249)
                value_250 = _Cell("productIcon")
                _roots.operands[-1].append(value_250)
                value_251 = _Cell(True)
                _roots.operands[-1].append(value_251)
                value_252 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_236, value_238, value_249, value_250, value_251)
                _roots.operands[-1].append(value_252)
                value_253 = _Cell(value_252)
                _roots.operands[-1].append(value_253)
                value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_225, value_253)
            with _roots.heap.statement_context:
                value_255 = state.global_packages_client_ui_primitives_src_icons__16eb787991.get()
                _roots.operands[-1].append(value_255)
                value_256 = _Cell(value_255)
                _roots.operands[-1].append(value_256)
                value_257 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_257)
                value_258 = _Cell("productIcon")
                _roots.operands[-1].append(value_258)
                value_259 = _Cell(2.0)
                _roots.operands[-1].append(value_259)
                value_260 = _Cell("")
                _roots.operands[-1].append(value_260)
                value_261 = _Cell(True)
                _roots.operands[-1].append(value_261)
                value_262 = _Cell(True)
                _roots.operands[-1].append(value_262)
                def value_263():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_263()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_264 = _roots.keep(value_263())
                value_265 = _Cell(value_264)
                _roots.operands[-1].append(value_265)
                value_266 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_257, value_258, value_259, value_260, value_261, value_262, value_265)
                _roots.operands[-1].append(value_266)
                value_267 = _Cell(value_266)
                _roots.operands[-1].append(value_267)
                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_268)
                value_269 = _Cell(value_268)
                _roots.operands[-1].append(value_269)
                with _roots.heap.scope_context:
                    try:
                        value_270 = "settings-outline"
                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_270,))
                        value_272 = _Cell(value_271)
                        value_273 = "regular"
                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_273,))
                        value_275 = _Cell(value_274)
                        value_276 = _Vector([value_272, value_275], 2)
                        local_t2p_l16613_9bf34b7416_276 = _roots.bind(_Cell(value_276))
                    finally:
                        _roots.heap.poll()
                    value_278 = _roots.keep(local_t2p_l16613_9bf34b7416_276)
                    value_279 = _roots.keep(value_278)
                value_280 = _Cell(value_279)
                _roots.operands[-1].append(value_280)
                value_281 = _Cell("productIcon")
                _roots.operands[-1].append(value_281)
                value_282 = _Cell(True)
                _roots.operands[-1].append(value_282)
                value_283 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_267, value_269, value_280, value_281, value_282)
                _roots.operands[-1].append(value_283)
                value_284 = _Cell(value_283)
                _roots.operands[-1].append(value_284)
                value_285 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_256, value_284)
            with _roots.heap.statement_context:
                value_286 = state.global_packages_client_ui_primitives_src_icons__6492f60211.get()
                _roots.operands[-1].append(value_286)
                value_287 = _Cell(value_286)
                _roots.operands[-1].append(value_287)
                value_288 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_288)
                value_289 = _Cell("productIcon")
                _roots.operands[-1].append(value_289)
                value_290 = _Cell(2.0)
                _roots.operands[-1].append(value_290)
                value_291 = _Cell("")
                _roots.operands[-1].append(value_291)
                value_292 = _Cell(True)
                _roots.operands[-1].append(value_292)
                value_293 = _Cell(True)
                _roots.operands[-1].append(value_293)
                def value_294():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_294()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_295 = _roots.keep(value_294())
                value_296 = _Cell(value_295)
                _roots.operands[-1].append(value_296)
                value_297 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_288, value_289, value_290, value_291, value_292, value_293, value_296)
                _roots.operands[-1].append(value_297)
                value_298 = _Cell(value_297)
                _roots.operands[-1].append(value_298)
                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_299)
                value_300 = _Cell(value_299)
                _roots.operands[-1].append(value_300)
                with _roots.heap.scope_context:
                    try:
                        value_301 = "settings-outline"
                        value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_301,))
                        value_303 = _Cell(value_302)
                        value_304 = "medium"
                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_304,))
                        value_306 = _Cell(value_305)
                        value_307 = _Vector([value_303, value_306], 2)
                        local_t2p_l16614_aecb85621a_307 = _roots.bind(_Cell(value_307))
                    finally:
                        _roots.heap.poll()
                    value_309 = _roots.keep(local_t2p_l16614_aecb85621a_307)
                    value_310 = _roots.keep(value_309)
                value_311 = _Cell(value_310)
                _roots.operands[-1].append(value_311)
                value_312 = _Cell("productIcon")
                _roots.operands[-1].append(value_312)
                value_313 = _Cell(True)
                _roots.operands[-1].append(value_313)
                value_314 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_298, value_300, value_311, value_312, value_313)
                _roots.operands[-1].append(value_314)
                value_315 = _Cell(value_314)
                _roots.operands[-1].append(value_315)
                value_316 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_287, value_315)
            with _roots.heap.statement_context:
                value_317 = state.global_packages_client_ui_primitives_src_icons__f2a5891add.get()
                _roots.operands[-1].append(value_317)
                value_318 = _Cell(value_317)
                _roots.operands[-1].append(value_318)
                value_319 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_319)
                value_320 = _Cell("productIcon")
                _roots.operands[-1].append(value_320)
                value_321 = _Cell(2.0)
                _roots.operands[-1].append(value_321)
                value_322 = _Cell("")
                _roots.operands[-1].append(value_322)
                value_323 = _Cell(True)
                _roots.operands[-1].append(value_323)
                value_324 = _Cell(True)
                _roots.operands[-1].append(value_324)
                def value_325():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_325()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_326 = _roots.keep(value_325())
                value_327 = _Cell(value_326)
                _roots.operands[-1].append(value_327)
                value_328 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_319, value_320, value_321, value_322, value_323, value_324, value_327)
                _roots.operands[-1].append(value_328)
                value_329 = _Cell(value_328)
                _roots.operands[-1].append(value_329)
                value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_330)
                value_331 = _Cell(value_330)
                _roots.operands[-1].append(value_331)
                with _roots.heap.scope_context:
                    try:
                        value_332 = "panel-left-outline"
                        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_332,))
                        value_334 = _Cell(value_333)
                        value_335 = "regular"
                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_335,))
                        value_337 = _Cell(value_336)
                        value_338 = _Vector([value_334, value_337], 2)
                        local_t2p_l16615_61d63e6072_338 = _roots.bind(_Cell(value_338))
                    finally:
                        _roots.heap.poll()
                    value_340 = _roots.keep(local_t2p_l16615_61d63e6072_338)
                    value_341 = _roots.keep(value_340)
                value_342 = _Cell(value_341)
                _roots.operands[-1].append(value_342)
                value_343 = _Cell("productIcon")
                _roots.operands[-1].append(value_343)
                value_344 = _Cell(True)
                _roots.operands[-1].append(value_344)
                value_345 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_329, value_331, value_342, value_343, value_344)
                _roots.operands[-1].append(value_345)
                value_346 = _Cell(value_345)
                _roots.operands[-1].append(value_346)
                value_347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_318, value_346)
            with _roots.heap.statement_context:
                value_348 = state.global_packages_client_ui_primitives_src_icons__bc974b611d.get()
                _roots.operands[-1].append(value_348)
                value_349 = _Cell(value_348)
                _roots.operands[-1].append(value_349)
                value_350 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_350)
                value_351 = _Cell("productIcon")
                _roots.operands[-1].append(value_351)
                value_352 = _Cell(2.0)
                _roots.operands[-1].append(value_352)
                value_353 = _Cell("")
                _roots.operands[-1].append(value_353)
                value_354 = _Cell(True)
                _roots.operands[-1].append(value_354)
                value_355 = _Cell(True)
                _roots.operands[-1].append(value_355)
                def value_356():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_356()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_357 = _roots.keep(value_356())
                value_358 = _Cell(value_357)
                _roots.operands[-1].append(value_358)
                value_359 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_350, value_351, value_352, value_353, value_354, value_355, value_358)
                _roots.operands[-1].append(value_359)
                value_360 = _Cell(value_359)
                _roots.operands[-1].append(value_360)
                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_361)
                value_362 = _Cell(value_361)
                _roots.operands[-1].append(value_362)
                with _roots.heap.scope_context:
                    try:
                        value_363 = "panel-left-outline"
                        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_363,))
                        value_365 = _Cell(value_364)
                        value_366 = "medium"
                        value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_366,))
                        value_368 = _Cell(value_367)
                        value_369 = _Vector([value_365, value_368], 2)
                        local_t2p_l16616_f3dc49586b_369 = _roots.bind(_Cell(value_369))
                    finally:
                        _roots.heap.poll()
                    value_371 = _roots.keep(local_t2p_l16616_f3dc49586b_369)
                    value_372 = _roots.keep(value_371)
                value_373 = _Cell(value_372)
                _roots.operands[-1].append(value_373)
                value_374 = _Cell("productIcon")
                _roots.operands[-1].append(value_374)
                value_375 = _Cell(True)
                _roots.operands[-1].append(value_375)
                value_376 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_360, value_362, value_373, value_374, value_375)
                _roots.operands[-1].append(value_376)
                value_377 = _Cell(value_376)
                _roots.operands[-1].append(value_377)
                value_378 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_349, value_377)
            with _roots.heap.statement_context:
                value_379 = state.global_packages_client_ui_primitives_src_icons__bfea6ede03.get()
                _roots.operands[-1].append(value_379)
                value_380 = _Cell(value_379)
                _roots.operands[-1].append(value_380)
                value_381 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_381)
                value_382 = _Cell("productIcon")
                _roots.operands[-1].append(value_382)
                value_383 = _Cell(2.0)
                _roots.operands[-1].append(value_383)
                value_384 = _Cell("")
                _roots.operands[-1].append(value_384)
                value_385 = _Cell(True)
                _roots.operands[-1].append(value_385)
                value_386 = _Cell(True)
                _roots.operands[-1].append(value_386)
                def value_387():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_387()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_388 = _roots.keep(value_387())
                value_389 = _Cell(value_388)
                _roots.operands[-1].append(value_389)
                value_390 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_381, value_382, value_383, value_384, value_385, value_386, value_389)
                _roots.operands[-1].append(value_390)
                value_391 = _Cell(value_390)
                _roots.operands[-1].append(value_391)
                value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_392)
                value_393 = _Cell(value_392)
                _roots.operands[-1].append(value_393)
                with _roots.heap.scope_context:
                    try:
                        value_394 = "ellipsis-outline"
                        value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_394,))
                        value_396 = _Cell(value_395)
                        value_397 = "regular"
                        value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_397,))
                        value_399 = _Cell(value_398)
                        value_400 = _Vector([value_396, value_399], 2)
                        local_t2p_l16617_8c5cdd63f7_400 = _roots.bind(_Cell(value_400))
                    finally:
                        _roots.heap.poll()
                    value_402 = _roots.keep(local_t2p_l16617_8c5cdd63f7_400)
                    value_403 = _roots.keep(value_402)
                value_404 = _Cell(value_403)
                _roots.operands[-1].append(value_404)
                value_405 = _Cell("productIcon")
                _roots.operands[-1].append(value_405)
                value_406 = _Cell(True)
                _roots.operands[-1].append(value_406)
                value_407 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_391, value_393, value_404, value_405, value_406)
                _roots.operands[-1].append(value_407)
                value_408 = _Cell(value_407)
                _roots.operands[-1].append(value_408)
                value_409 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_380, value_408)
            with _roots.heap.statement_context:
                value_410 = state.global_packages_client_ui_primitives_src_icons__167c9d010f.get()
                _roots.operands[-1].append(value_410)
                value_411 = _Cell(value_410)
                _roots.operands[-1].append(value_411)
                value_412 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_412)
                value_413 = _Cell("productIcon")
                _roots.operands[-1].append(value_413)
                value_414 = _Cell(2.0)
                _roots.operands[-1].append(value_414)
                value_415 = _Cell("")
                _roots.operands[-1].append(value_415)
                value_416 = _Cell(True)
                _roots.operands[-1].append(value_416)
                value_417 = _Cell(True)
                _roots.operands[-1].append(value_417)
                def value_418():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_418()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_419 = _roots.keep(value_418())
                value_420 = _Cell(value_419)
                _roots.operands[-1].append(value_420)
                value_421 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_412, value_413, value_414, value_415, value_416, value_417, value_420)
                _roots.operands[-1].append(value_421)
                value_422 = _Cell(value_421)
                _roots.operands[-1].append(value_422)
                value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_423)
                value_424 = _Cell(value_423)
                _roots.operands[-1].append(value_424)
                with _roots.heap.scope_context:
                    try:
                        value_425 = "ellipsis-outline"
                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_425,))
                        value_427 = _Cell(value_426)
                        value_428 = "medium"
                        value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_428,))
                        value_430 = _Cell(value_429)
                        value_431 = _Vector([value_427, value_430], 2)
                        local_t2p_l16618_db3dfacd30_431 = _roots.bind(_Cell(value_431))
                    finally:
                        _roots.heap.poll()
                    value_433 = _roots.keep(local_t2p_l16618_db3dfacd30_431)
                    value_434 = _roots.keep(value_433)
                value_435 = _Cell(value_434)
                _roots.operands[-1].append(value_435)
                value_436 = _Cell("productIcon")
                _roots.operands[-1].append(value_436)
                value_437 = _Cell(True)
                _roots.operands[-1].append(value_437)
                value_438 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_422, value_424, value_435, value_436, value_437)
                _roots.operands[-1].append(value_438)
                value_439 = _Cell(value_438)
                _roots.operands[-1].append(value_439)
                value_440 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_411, value_439)
            with _roots.heap.statement_context:
                value_441 = state.global_packages_client_ui_primitives_src_icons__2442618146.get()
                _roots.operands[-1].append(value_441)
                value_442 = _Cell(value_441)
                _roots.operands[-1].append(value_442)
                value_443 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_443)
                value_444 = _Cell("productIcon")
                _roots.operands[-1].append(value_444)
                value_445 = _Cell(2.0)
                _roots.operands[-1].append(value_445)
                value_446 = _Cell("")
                _roots.operands[-1].append(value_446)
                value_447 = _Cell(True)
                _roots.operands[-1].append(value_447)
                value_448 = _Cell(True)
                _roots.operands[-1].append(value_448)
                def value_449():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_449()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_450 = _roots.keep(value_449())
                value_451 = _Cell(value_450)
                _roots.operands[-1].append(value_451)
                value_452 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_443, value_444, value_445, value_446, value_447, value_448, value_451)
                _roots.operands[-1].append(value_452)
                value_453 = _Cell(value_452)
                _roots.operands[-1].append(value_453)
                value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_454)
                value_455 = _Cell(value_454)
                _roots.operands[-1].append(value_455)
                with _roots.heap.scope_context:
                    try:
                        value_456 = "plus-outline"
                        value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_456,))
                        value_458 = _Cell(value_457)
                        value_459 = "regular"
                        value_460 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_459,))
                        value_461 = _Cell(value_460)
                        value_462 = _Vector([value_458, value_461], 2)
                        local_t2p_l16619_f7e17e8eba_462 = _roots.bind(_Cell(value_462))
                    finally:
                        _roots.heap.poll()
                    value_464 = _roots.keep(local_t2p_l16619_f7e17e8eba_462)
                    value_465 = _roots.keep(value_464)
                value_466 = _Cell(value_465)
                _roots.operands[-1].append(value_466)
                value_467 = _Cell("productIcon")
                _roots.operands[-1].append(value_467)
                value_468 = _Cell(True)
                _roots.operands[-1].append(value_468)
                value_469 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_453, value_455, value_466, value_467, value_468)
                _roots.operands[-1].append(value_469)
                value_470 = _Cell(value_469)
                _roots.operands[-1].append(value_470)
                value_471 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_442, value_470)
            with _roots.heap.statement_context:
                value_472 = state.global_packages_client_ui_primitives_src_icons__863d40e7a5.get()
                _roots.operands[-1].append(value_472)
                value_473 = _Cell(value_472)
                _roots.operands[-1].append(value_473)
                value_474 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_474)
                value_475 = _Cell("productIcon")
                _roots.operands[-1].append(value_475)
                value_476 = _Cell(2.0)
                _roots.operands[-1].append(value_476)
                value_477 = _Cell("")
                _roots.operands[-1].append(value_477)
                value_478 = _Cell(True)
                _roots.operands[-1].append(value_478)
                value_479 = _Cell(True)
                _roots.operands[-1].append(value_479)
                def value_480():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_480()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_481 = _roots.keep(value_480())
                value_482 = _Cell(value_481)
                _roots.operands[-1].append(value_482)
                value_483 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_474, value_475, value_476, value_477, value_478, value_479, value_482)
                _roots.operands[-1].append(value_483)
                value_484 = _Cell(value_483)
                _roots.operands[-1].append(value_484)
                value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_485)
                value_486 = _Cell(value_485)
                _roots.operands[-1].append(value_486)
                with _roots.heap.scope_context:
                    try:
                        value_487 = "plus-outline"
                        value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_487,))
                        value_489 = _Cell(value_488)
                        value_490 = "medium"
                        value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_490,))
                        value_492 = _Cell(value_491)
                        value_493 = _Vector([value_489, value_492], 2)
                        local_t2p_l16620_c75e897198_493 = _roots.bind(_Cell(value_493))
                    finally:
                        _roots.heap.poll()
                    value_495 = _roots.keep(local_t2p_l16620_c75e897198_493)
                    value_496 = _roots.keep(value_495)
                value_497 = _Cell(value_496)
                _roots.operands[-1].append(value_497)
                value_498 = _Cell("productIcon")
                _roots.operands[-1].append(value_498)
                value_499 = _Cell(True)
                _roots.operands[-1].append(value_499)
                value_500 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_484, value_486, value_497, value_498, value_499)
                _roots.operands[-1].append(value_500)
                value_501 = _Cell(value_500)
                _roots.operands[-1].append(value_501)
                value_502 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_473, value_501)
            with _roots.heap.statement_context:
                value_503 = state.global_packages_client_ui_primitives_src_icons__304018d3d9.get()
                _roots.operands[-1].append(value_503)
                value_504 = _Cell(value_503)
                _roots.operands[-1].append(value_504)
                value_505 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_505)
                value_506 = _Cell("productIcon")
                _roots.operands[-1].append(value_506)
                value_507 = _Cell(2.0)
                _roots.operands[-1].append(value_507)
                value_508 = _Cell("")
                _roots.operands[-1].append(value_508)
                value_509 = _Cell(True)
                _roots.operands[-1].append(value_509)
                value_510 = _Cell(True)
                _roots.operands[-1].append(value_510)
                def value_511():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_511()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_512 = _roots.keep(value_511())
                value_513 = _Cell(value_512)
                _roots.operands[-1].append(value_513)
                value_514 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_505, value_506, value_507, value_508, value_509, value_510, value_513)
                _roots.operands[-1].append(value_514)
                value_515 = _Cell(value_514)
                _roots.operands[-1].append(value_515)
                value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_516)
                value_517 = _Cell(value_516)
                _roots.operands[-1].append(value_517)
                with _roots.heap.scope_context:
                    try:
                        value_518 = "check-outline"
                        value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_518,))
                        value_520 = _Cell(value_519)
                        value_521 = "regular"
                        value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_521,))
                        value_523 = _Cell(value_522)
                        value_524 = _Vector([value_520, value_523], 2)
                        local_t2p_l16621_de819db3ac_524 = _roots.bind(_Cell(value_524))
                    finally:
                        _roots.heap.poll()
                    value_526 = _roots.keep(local_t2p_l16621_de819db3ac_524)
                    value_527 = _roots.keep(value_526)
                value_528 = _Cell(value_527)
                _roots.operands[-1].append(value_528)
                value_529 = _Cell("productIcon")
                _roots.operands[-1].append(value_529)
                value_530 = _Cell(True)
                _roots.operands[-1].append(value_530)
                value_531 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_515, value_517, value_528, value_529, value_530)
                _roots.operands[-1].append(value_531)
                value_532 = _Cell(value_531)
                _roots.operands[-1].append(value_532)
                value_533 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_504, value_532)
            with _roots.heap.statement_context:
                value_534 = state.global_packages_client_ui_primitives_src_icons__6e865cd3c9.get()
                _roots.operands[-1].append(value_534)
                value_535 = _Cell(value_534)
                _roots.operands[-1].append(value_535)
                value_536 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_536)
                value_537 = _Cell("productIcon")
                _roots.operands[-1].append(value_537)
                value_538 = _Cell(2.0)
                _roots.operands[-1].append(value_538)
                value_539 = _Cell("")
                _roots.operands[-1].append(value_539)
                value_540 = _Cell(True)
                _roots.operands[-1].append(value_540)
                value_541 = _Cell(True)
                _roots.operands[-1].append(value_541)
                def value_542():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_542()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_543 = _roots.keep(value_542())
                value_544 = _Cell(value_543)
                _roots.operands[-1].append(value_544)
                value_545 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_536, value_537, value_538, value_539, value_540, value_541, value_544)
                _roots.operands[-1].append(value_545)
                value_546 = _Cell(value_545)
                _roots.operands[-1].append(value_546)
                value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_547)
                value_548 = _Cell(value_547)
                _roots.operands[-1].append(value_548)
                with _roots.heap.scope_context:
                    try:
                        value_549 = "check-outline"
                        value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_549,))
                        value_551 = _Cell(value_550)
                        value_552 = "medium"
                        value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_552,))
                        value_554 = _Cell(value_553)
                        value_555 = _Vector([value_551, value_554], 2)
                        local_t2p_l16622_bc2a7aad40_555 = _roots.bind(_Cell(value_555))
                    finally:
                        _roots.heap.poll()
                    value_557 = _roots.keep(local_t2p_l16622_bc2a7aad40_555)
                    value_558 = _roots.keep(value_557)
                value_559 = _Cell(value_558)
                _roots.operands[-1].append(value_559)
                value_560 = _Cell("productIcon")
                _roots.operands[-1].append(value_560)
                value_561 = _Cell(True)
                _roots.operands[-1].append(value_561)
                value_562 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_546, value_548, value_559, value_560, value_561)
                _roots.operands[-1].append(value_562)
                value_563 = _Cell(value_562)
                _roots.operands[-1].append(value_563)
                value_564 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_535, value_563)
            with _roots.heap.statement_context:
                value_565 = state.global_packages_client_ui_primitives_src_icons__b16f9f619a.get()
                _roots.operands[-1].append(value_565)
                value_566 = _Cell(value_565)
                _roots.operands[-1].append(value_566)
                value_567 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_567)
                value_568 = _Cell("productIcon")
                _roots.operands[-1].append(value_568)
                value_569 = _Cell(2.0)
                _roots.operands[-1].append(value_569)
                value_570 = _Cell("")
                _roots.operands[-1].append(value_570)
                value_571 = _Cell(True)
                _roots.operands[-1].append(value_571)
                value_572 = _Cell(True)
                _roots.operands[-1].append(value_572)
                def value_573():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_573()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_574 = _roots.keep(value_573())
                value_575 = _Cell(value_574)
                _roots.operands[-1].append(value_575)
                value_576 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_567, value_568, value_569, value_570, value_571, value_572, value_575)
                _roots.operands[-1].append(value_576)
                value_577 = _Cell(value_576)
                _roots.operands[-1].append(value_577)
                value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_578)
                value_579 = _Cell(value_578)
                _roots.operands[-1].append(value_579)
                with _roots.heap.scope_context:
                    try:
                        value_580 = "branch-outline"
                        value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_580,))
                        value_582 = _Cell(value_581)
                        value_583 = "regular"
                        value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_583,))
                        value_585 = _Cell(value_584)
                        value_586 = _Vector([value_582, value_585], 2)
                        local_t2p_l16623_01293b8b59_586 = _roots.bind(_Cell(value_586))
                    finally:
                        _roots.heap.poll()
                    value_588 = _roots.keep(local_t2p_l16623_01293b8b59_586)
                    value_589 = _roots.keep(value_588)
                value_590 = _Cell(value_589)
                _roots.operands[-1].append(value_590)
                value_591 = _Cell("productIcon")
                _roots.operands[-1].append(value_591)
                value_592 = _Cell(True)
                _roots.operands[-1].append(value_592)
                value_593 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_577, value_579, value_590, value_591, value_592)
                _roots.operands[-1].append(value_593)
                value_594 = _Cell(value_593)
                _roots.operands[-1].append(value_594)
                value_595 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_566, value_594)
            with _roots.heap.statement_context:
                value_596 = state.global_packages_client_ui_primitives_src_icons__f4d8e29448.get()
                _roots.operands[-1].append(value_596)
                value_597 = _Cell(value_596)
                _roots.operands[-1].append(value_597)
                value_598 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_598)
                value_599 = _Cell("productIcon")
                _roots.operands[-1].append(value_599)
                value_600 = _Cell(2.0)
                _roots.operands[-1].append(value_600)
                value_601 = _Cell("")
                _roots.operands[-1].append(value_601)
                value_602 = _Cell(True)
                _roots.operands[-1].append(value_602)
                value_603 = _Cell(True)
                _roots.operands[-1].append(value_603)
                def value_604():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_604()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_605 = _roots.keep(value_604())
                value_606 = _Cell(value_605)
                _roots.operands[-1].append(value_606)
                value_607 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_598, value_599, value_600, value_601, value_602, value_603, value_606)
                _roots.operands[-1].append(value_607)
                value_608 = _Cell(value_607)
                _roots.operands[-1].append(value_608)
                value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_609)
                value_610 = _Cell(value_609)
                _roots.operands[-1].append(value_610)
                with _roots.heap.scope_context:
                    try:
                        value_611 = "branch-outline"
                        value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_611,))
                        value_613 = _Cell(value_612)
                        value_614 = "medium"
                        value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_614,))
                        value_616 = _Cell(value_615)
                        value_617 = _Vector([value_613, value_616], 2)
                        local_t2p_l16624_0db2ad0ad6_617 = _roots.bind(_Cell(value_617))
                    finally:
                        _roots.heap.poll()
                    value_619 = _roots.keep(local_t2p_l16624_0db2ad0ad6_617)
                    value_620 = _roots.keep(value_619)
                value_621 = _Cell(value_620)
                _roots.operands[-1].append(value_621)
                value_622 = _Cell("productIcon")
                _roots.operands[-1].append(value_622)
                value_623 = _Cell(True)
                _roots.operands[-1].append(value_623)
                value_624 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_608, value_610, value_621, value_622, value_623)
                _roots.operands[-1].append(value_624)
                value_625 = _Cell(value_624)
                _roots.operands[-1].append(value_625)
                value_626 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_597, value_625)
            with _roots.heap.statement_context:
                value_627 = state.global_packages_client_ui_primitives_src_icons__0a246ee558.get()
                _roots.operands[-1].append(value_627)
                value_628 = _Cell(value_627)
                _roots.operands[-1].append(value_628)
                value_629 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_629)
                value_630 = _Cell("productIcon")
                _roots.operands[-1].append(value_630)
                value_631 = _Cell(2.0)
                _roots.operands[-1].append(value_631)
                value_632 = _Cell("")
                _roots.operands[-1].append(value_632)
                value_633 = _Cell(True)
                _roots.operands[-1].append(value_633)
                value_634 = _Cell(True)
                _roots.operands[-1].append(value_634)
                def value_635():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_635()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_636 = _roots.keep(value_635())
                value_637 = _Cell(value_636)
                _roots.operands[-1].append(value_637)
                value_638 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_629, value_630, value_631, value_632, value_633, value_634, value_637)
                _roots.operands[-1].append(value_638)
                value_639 = _Cell(value_638)
                _roots.operands[-1].append(value_639)
                value_640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_640)
                value_641 = _Cell(value_640)
                _roots.operands[-1].append(value_641)
                with _roots.heap.scope_context:
                    try:
                        value_642 = "chevron-down-outline"
                        value_643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_642,))
                        value_644 = _Cell(value_643)
                        value_645 = "regular"
                        value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_645,))
                        value_647 = _Cell(value_646)
                        value_648 = _Vector([value_644, value_647], 2)
                        local_t2p_l16625_86b7f0cae0_648 = _roots.bind(_Cell(value_648))
                    finally:
                        _roots.heap.poll()
                    value_650 = _roots.keep(local_t2p_l16625_86b7f0cae0_648)
                    value_651 = _roots.keep(value_650)
                value_652 = _Cell(value_651)
                _roots.operands[-1].append(value_652)
                value_653 = _Cell("productIcon")
                _roots.operands[-1].append(value_653)
                value_654 = _Cell(True)
                _roots.operands[-1].append(value_654)
                value_655 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_639, value_641, value_652, value_653, value_654)
                _roots.operands[-1].append(value_655)
                value_656 = _Cell(value_655)
                _roots.operands[-1].append(value_656)
                value_657 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_628, value_656)
            with _roots.heap.statement_context:
                value_658 = state.global_packages_client_ui_primitives_src_icons__2b5b5ac72b.get()
                _roots.operands[-1].append(value_658)
                value_659 = _Cell(value_658)
                _roots.operands[-1].append(value_659)
                value_660 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_660)
                value_661 = _Cell("productIcon")
                _roots.operands[-1].append(value_661)
                value_662 = _Cell(2.0)
                _roots.operands[-1].append(value_662)
                value_663 = _Cell("")
                _roots.operands[-1].append(value_663)
                value_664 = _Cell(True)
                _roots.operands[-1].append(value_664)
                value_665 = _Cell(True)
                _roots.operands[-1].append(value_665)
                def value_666():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_666()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_667 = _roots.keep(value_666())
                value_668 = _Cell(value_667)
                _roots.operands[-1].append(value_668)
                value_669 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_660, value_661, value_662, value_663, value_664, value_665, value_668)
                _roots.operands[-1].append(value_669)
                value_670 = _Cell(value_669)
                _roots.operands[-1].append(value_670)
                value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_671)
                value_672 = _Cell(value_671)
                _roots.operands[-1].append(value_672)
                with _roots.heap.scope_context:
                    try:
                        value_673 = "chevron-down-outline"
                        value_674 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_673,))
                        value_675 = _Cell(value_674)
                        value_676 = "medium"
                        value_677 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_676,))
                        value_678 = _Cell(value_677)
                        value_679 = _Vector([value_675, value_678], 2)
                        local_t2p_l16626_ca8dfaee04_679 = _roots.bind(_Cell(value_679))
                    finally:
                        _roots.heap.poll()
                    value_681 = _roots.keep(local_t2p_l16626_ca8dfaee04_679)
                    value_682 = _roots.keep(value_681)
                value_683 = _Cell(value_682)
                _roots.operands[-1].append(value_683)
                value_684 = _Cell("productIcon")
                _roots.operands[-1].append(value_684)
                value_685 = _Cell(True)
                _roots.operands[-1].append(value_685)
                value_686 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_670, value_672, value_683, value_684, value_685)
                _roots.operands[-1].append(value_686)
                value_687 = _Cell(value_686)
                _roots.operands[-1].append(value_687)
                value_688 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_659, value_687)
            with _roots.heap.statement_context:
                value_689 = state.global_packages_client_ui_primitives_src_icons__ec27ab04b1.get()
                _roots.operands[-1].append(value_689)
                value_690 = _Cell(value_689)
                _roots.operands[-1].append(value_690)
                value_691 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_691)
                value_692 = _Cell("productIcon")
                _roots.operands[-1].append(value_692)
                value_693 = _Cell(2.0)
                _roots.operands[-1].append(value_693)
                value_694 = _Cell("")
                _roots.operands[-1].append(value_694)
                value_695 = _Cell(True)
                _roots.operands[-1].append(value_695)
                value_696 = _Cell(True)
                _roots.operands[-1].append(value_696)
                def value_697():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_697()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_698 = _roots.keep(value_697())
                value_699 = _Cell(value_698)
                _roots.operands[-1].append(value_699)
                value_700 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_691, value_692, value_693, value_694, value_695, value_696, value_699)
                _roots.operands[-1].append(value_700)
                value_701 = _Cell(value_700)
                _roots.operands[-1].append(value_701)
                value_702 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_702)
                value_703 = _Cell(value_702)
                _roots.operands[-1].append(value_703)
                with _roots.heap.scope_context:
                    try:
                        value_704 = "chevron-left-outline"
                        value_705 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_704,))
                        value_706 = _Cell(value_705)
                        value_707 = "regular"
                        value_708 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_707,))
                        value_709 = _Cell(value_708)
                        value_710 = _Vector([value_706, value_709], 2)
                        local_t2p_l16627_8f1b85a0cc_710 = _roots.bind(_Cell(value_710))
                    finally:
                        _roots.heap.poll()
                    value_712 = _roots.keep(local_t2p_l16627_8f1b85a0cc_710)
                    value_713 = _roots.keep(value_712)
                value_714 = _Cell(value_713)
                _roots.operands[-1].append(value_714)
                value_715 = _Cell("productIcon")
                _roots.operands[-1].append(value_715)
                value_716 = _Cell(True)
                _roots.operands[-1].append(value_716)
                value_717 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_701, value_703, value_714, value_715, value_716)
                _roots.operands[-1].append(value_717)
                value_718 = _Cell(value_717)
                _roots.operands[-1].append(value_718)
                value_719 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_690, value_718)
            with _roots.heap.statement_context:
                value_720 = state.global_packages_client_ui_primitives_src_icons__b1bfb246ea.get()
                _roots.operands[-1].append(value_720)
                value_721 = _Cell(value_720)
                _roots.operands[-1].append(value_721)
                value_722 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_722)
                value_723 = _Cell("productIcon")
                _roots.operands[-1].append(value_723)
                value_724 = _Cell(2.0)
                _roots.operands[-1].append(value_724)
                value_725 = _Cell("")
                _roots.operands[-1].append(value_725)
                value_726 = _Cell(True)
                _roots.operands[-1].append(value_726)
                value_727 = _Cell(True)
                _roots.operands[-1].append(value_727)
                def value_728():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_728()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_729 = _roots.keep(value_728())
                value_730 = _Cell(value_729)
                _roots.operands[-1].append(value_730)
                value_731 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_722, value_723, value_724, value_725, value_726, value_727, value_730)
                _roots.operands[-1].append(value_731)
                value_732 = _Cell(value_731)
                _roots.operands[-1].append(value_732)
                value_733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_733)
                value_734 = _Cell(value_733)
                _roots.operands[-1].append(value_734)
                with _roots.heap.scope_context:
                    try:
                        value_735 = "chevron-left-outline"
                        value_736 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_735,))
                        value_737 = _Cell(value_736)
                        value_738 = "medium"
                        value_739 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_738,))
                        value_740 = _Cell(value_739)
                        value_741 = _Vector([value_737, value_740], 2)
                        local_t2p_l16628_ccb8341b8f_741 = _roots.bind(_Cell(value_741))
                    finally:
                        _roots.heap.poll()
                    value_743 = _roots.keep(local_t2p_l16628_ccb8341b8f_741)
                    value_744 = _roots.keep(value_743)
                value_745 = _Cell(value_744)
                _roots.operands[-1].append(value_745)
                value_746 = _Cell("productIcon")
                _roots.operands[-1].append(value_746)
                value_747 = _Cell(True)
                _roots.operands[-1].append(value_747)
                value_748 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_732, value_734, value_745, value_746, value_747)
                _roots.operands[-1].append(value_748)
                value_749 = _Cell(value_748)
                _roots.operands[-1].append(value_749)
                value_750 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_721, value_749)
            with _roots.heap.statement_context:
                value_751 = state.global_packages_client_ui_primitives_src_icons__fc25422f93.get()
                _roots.operands[-1].append(value_751)
                value_752 = _Cell(value_751)
                _roots.operands[-1].append(value_752)
                value_753 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_753)
                value_754 = _Cell("productIcon")
                _roots.operands[-1].append(value_754)
                value_755 = _Cell(2.0)
                _roots.operands[-1].append(value_755)
                value_756 = _Cell("")
                _roots.operands[-1].append(value_756)
                value_757 = _Cell(True)
                _roots.operands[-1].append(value_757)
                value_758 = _Cell(True)
                _roots.operands[-1].append(value_758)
                def value_759():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_759()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_760 = _roots.keep(value_759())
                value_761 = _Cell(value_760)
                _roots.operands[-1].append(value_761)
                value_762 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_753, value_754, value_755, value_756, value_757, value_758, value_761)
                _roots.operands[-1].append(value_762)
                value_763 = _Cell(value_762)
                _roots.operands[-1].append(value_763)
                value_764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_764)
                value_765 = _Cell(value_764)
                _roots.operands[-1].append(value_765)
                with _roots.heap.scope_context:
                    try:
                        value_766 = "chevron-right-outline"
                        value_767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_766,))
                        value_768 = _Cell(value_767)
                        value_769 = "regular"
                        value_770 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_769,))
                        value_771 = _Cell(value_770)
                        value_772 = _Vector([value_768, value_771], 2)
                        local_t2p_l16629_2371fd7076_772 = _roots.bind(_Cell(value_772))
                    finally:
                        _roots.heap.poll()
                    value_774 = _roots.keep(local_t2p_l16629_2371fd7076_772)
                    value_775 = _roots.keep(value_774)
                value_776 = _Cell(value_775)
                _roots.operands[-1].append(value_776)
                value_777 = _Cell("productIcon")
                _roots.operands[-1].append(value_777)
                value_778 = _Cell(True)
                _roots.operands[-1].append(value_778)
                value_779 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_763, value_765, value_776, value_777, value_778)
                _roots.operands[-1].append(value_779)
                value_780 = _Cell(value_779)
                _roots.operands[-1].append(value_780)
                value_781 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_752, value_780)
            with _roots.heap.statement_context:
                value_782 = state.global_packages_client_ui_primitives_src_icons__d4db703109.get()
                _roots.operands[-1].append(value_782)
                value_783 = _Cell(value_782)
                _roots.operands[-1].append(value_783)
                value_784 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_784)
                value_785 = _Cell("productIcon")
                _roots.operands[-1].append(value_785)
                value_786 = _Cell(2.0)
                _roots.operands[-1].append(value_786)
                value_787 = _Cell("")
                _roots.operands[-1].append(value_787)
                value_788 = _Cell(True)
                _roots.operands[-1].append(value_788)
                value_789 = _Cell(True)
                _roots.operands[-1].append(value_789)
                def value_790():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_790()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_791 = _roots.keep(value_790())
                value_792 = _Cell(value_791)
                _roots.operands[-1].append(value_792)
                value_793 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_784, value_785, value_786, value_787, value_788, value_789, value_792)
                _roots.operands[-1].append(value_793)
                value_794 = _Cell(value_793)
                _roots.operands[-1].append(value_794)
                value_795 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_795)
                value_796 = _Cell(value_795)
                _roots.operands[-1].append(value_796)
                with _roots.heap.scope_context:
                    try:
                        value_797 = "chevron-right-outline"
                        value_798 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_797,))
                        value_799 = _Cell(value_798)
                        value_800 = "medium"
                        value_801 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_800,))
                        value_802 = _Cell(value_801)
                        value_803 = _Vector([value_799, value_802], 2)
                        local_t2p_l16630_a1b739bca2_803 = _roots.bind(_Cell(value_803))
                    finally:
                        _roots.heap.poll()
                    value_805 = _roots.keep(local_t2p_l16630_a1b739bca2_803)
                    value_806 = _roots.keep(value_805)
                value_807 = _Cell(value_806)
                _roots.operands[-1].append(value_807)
                value_808 = _Cell("productIcon")
                _roots.operands[-1].append(value_808)
                value_809 = _Cell(True)
                _roots.operands[-1].append(value_809)
                value_810 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_794, value_796, value_807, value_808, value_809)
                _roots.operands[-1].append(value_810)
                value_811 = _Cell(value_810)
                _roots.operands[-1].append(value_811)
                value_812 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_783, value_811)
            with _roots.heap.statement_context:
                value_813 = state.global_packages_client_ui_primitives_src_icons__ebf0916070.get()
                _roots.operands[-1].append(value_813)
                value_814 = _Cell(value_813)
                _roots.operands[-1].append(value_814)
                value_815 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_815)
                value_816 = _Cell("productIcon")
                _roots.operands[-1].append(value_816)
                value_817 = _Cell(2.0)
                _roots.operands[-1].append(value_817)
                value_818 = _Cell("")
                _roots.operands[-1].append(value_818)
                value_819 = _Cell(True)
                _roots.operands[-1].append(value_819)
                value_820 = _Cell(True)
                _roots.operands[-1].append(value_820)
                def value_821():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_821()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_822 = _roots.keep(value_821())
                value_823 = _Cell(value_822)
                _roots.operands[-1].append(value_823)
                value_824 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_815, value_816, value_817, value_818, value_819, value_820, value_823)
                _roots.operands[-1].append(value_824)
                value_825 = _Cell(value_824)
                _roots.operands[-1].append(value_825)
                value_826 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_826)
                value_827 = _Cell(value_826)
                _roots.operands[-1].append(value_827)
                with _roots.heap.scope_context:
                    try:
                        value_828 = "triangle-right-fill"
                        value_829 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_828,))
                        value_830 = _Cell(value_829)
                        value_831 = "regular"
                        value_832 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_831,))
                        value_833 = _Cell(value_832)
                        value_834 = _Vector([value_830, value_833], 2)
                        local_t2p_l16631_f00ae4f61f_834 = _roots.bind(_Cell(value_834))
                    finally:
                        _roots.heap.poll()
                    value_836 = _roots.keep(local_t2p_l16631_f00ae4f61f_834)
                    value_837 = _roots.keep(value_836)
                value_838 = _Cell(value_837)
                _roots.operands[-1].append(value_838)
                value_839 = _Cell("productIcon")
                _roots.operands[-1].append(value_839)
                value_840 = _Cell(True)
                _roots.operands[-1].append(value_840)
                value_841 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_825, value_827, value_838, value_839, value_840)
                _roots.operands[-1].append(value_841)
                value_842 = _Cell(value_841)
                _roots.operands[-1].append(value_842)
                value_843 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_814, value_842)
            with _roots.heap.statement_context:
                value_844 = state.global_packages_client_ui_primitives_src_icons__1a7dcbb2bd.get()
                _roots.operands[-1].append(value_844)
                value_845 = _Cell(value_844)
                _roots.operands[-1].append(value_845)
                value_846 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_846)
                value_847 = _Cell("productIcon")
                _roots.operands[-1].append(value_847)
                value_848 = _Cell(2.0)
                _roots.operands[-1].append(value_848)
                value_849 = _Cell("")
                _roots.operands[-1].append(value_849)
                value_850 = _Cell(True)
                _roots.operands[-1].append(value_850)
                value_851 = _Cell(True)
                _roots.operands[-1].append(value_851)
                def value_852():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_852()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_853 = _roots.keep(value_852())
                value_854 = _Cell(value_853)
                _roots.operands[-1].append(value_854)
                value_855 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_846, value_847, value_848, value_849, value_850, value_851, value_854)
                _roots.operands[-1].append(value_855)
                value_856 = _Cell(value_855)
                _roots.operands[-1].append(value_856)
                value_857 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_857)
                value_858 = _Cell(value_857)
                _roots.operands[-1].append(value_858)
                with _roots.heap.scope_context:
                    try:
                        value_859 = "triangle-right-fill"
                        value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_859,))
                        value_861 = _Cell(value_860)
                        value_862 = "medium"
                        value_863 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_862,))
                        value_864 = _Cell(value_863)
                        value_865 = _Vector([value_861, value_864], 2)
                        local_t2p_l16632_689d8d6f24_865 = _roots.bind(_Cell(value_865))
                    finally:
                        _roots.heap.poll()
                    value_867 = _roots.keep(local_t2p_l16632_689d8d6f24_865)
                    value_868 = _roots.keep(value_867)
                value_869 = _Cell(value_868)
                _roots.operands[-1].append(value_869)
                value_870 = _Cell("productIcon")
                _roots.operands[-1].append(value_870)
                value_871 = _Cell(True)
                _roots.operands[-1].append(value_871)
                value_872 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_856, value_858, value_869, value_870, value_871)
                _roots.operands[-1].append(value_872)
                value_873 = _Cell(value_872)
                _roots.operands[-1].append(value_873)
                value_874 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_845, value_873)
            with _roots.heap.statement_context:
                value_875 = state.global_packages_client_ui_primitives_src_icons__fad99557ba.get()
                _roots.operands[-1].append(value_875)
                value_876 = _Cell(value_875)
                _roots.operands[-1].append(value_876)
                value_877 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_877)
                value_878 = _Cell("productIcon")
                _roots.operands[-1].append(value_878)
                value_879 = _Cell(2.0)
                _roots.operands[-1].append(value_879)
                value_880 = _Cell("")
                _roots.operands[-1].append(value_880)
                value_881 = _Cell(True)
                _roots.operands[-1].append(value_881)
                value_882 = _Cell(True)
                _roots.operands[-1].append(value_882)
                def value_883():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_883()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_884 = _roots.keep(value_883())
                value_885 = _Cell(value_884)
                _roots.operands[-1].append(value_885)
                value_886 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_877, value_878, value_879, value_880, value_881, value_882, value_885)
                _roots.operands[-1].append(value_886)
                value_887 = _Cell(value_886)
                _roots.operands[-1].append(value_887)
                value_888 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_888)
                value_889 = _Cell(value_888)
                _roots.operands[-1].append(value_889)
                with _roots.heap.scope_context:
                    try:
                        value_890 = "chevron-up-outline"
                        value_891 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_890,))
                        value_892 = _Cell(value_891)
                        value_893 = "regular"
                        value_894 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_893,))
                        value_895 = _Cell(value_894)
                        value_896 = _Vector([value_892, value_895], 2)
                        local_t2p_l16633_c705a5f77c_896 = _roots.bind(_Cell(value_896))
                    finally:
                        _roots.heap.poll()
                    value_898 = _roots.keep(local_t2p_l16633_c705a5f77c_896)
                    value_899 = _roots.keep(value_898)
                value_900 = _Cell(value_899)
                _roots.operands[-1].append(value_900)
                value_901 = _Cell("productIcon")
                _roots.operands[-1].append(value_901)
                value_902 = _Cell(True)
                _roots.operands[-1].append(value_902)
                value_903 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_887, value_889, value_900, value_901, value_902)
                _roots.operands[-1].append(value_903)
                value_904 = _Cell(value_903)
                _roots.operands[-1].append(value_904)
                value_905 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_876, value_904)
            with _roots.heap.statement_context:
                value_906 = state.global_packages_client_ui_primitives_src_icons__ec42a7e31a.get()
                _roots.operands[-1].append(value_906)
                value_907 = _Cell(value_906)
                _roots.operands[-1].append(value_907)
                value_908 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_908)
                value_909 = _Cell("productIcon")
                _roots.operands[-1].append(value_909)
                value_910 = _Cell(2.0)
                _roots.operands[-1].append(value_910)
                value_911 = _Cell("")
                _roots.operands[-1].append(value_911)
                value_912 = _Cell(True)
                _roots.operands[-1].append(value_912)
                value_913 = _Cell(True)
                _roots.operands[-1].append(value_913)
                def value_914():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_914()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_915 = _roots.keep(value_914())
                value_916 = _Cell(value_915)
                _roots.operands[-1].append(value_916)
                value_917 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_908, value_909, value_910, value_911, value_912, value_913, value_916)
                _roots.operands[-1].append(value_917)
                value_918 = _Cell(value_917)
                _roots.operands[-1].append(value_918)
                value_919 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_919)
                value_920 = _Cell(value_919)
                _roots.operands[-1].append(value_920)
                with _roots.heap.scope_context:
                    try:
                        value_921 = "chevron-up-outline"
                        value_922 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_921,))
                        value_923 = _Cell(value_922)
                        value_924 = "medium"
                        value_925 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_924,))
                        value_926 = _Cell(value_925)
                        value_927 = _Vector([value_923, value_926], 2)
                        local_t2p_l16634_e4263e950a_927 = _roots.bind(_Cell(value_927))
                    finally:
                        _roots.heap.poll()
                    value_929 = _roots.keep(local_t2p_l16634_e4263e950a_927)
                    value_930 = _roots.keep(value_929)
                value_931 = _Cell(value_930)
                _roots.operands[-1].append(value_931)
                value_932 = _Cell("productIcon")
                _roots.operands[-1].append(value_932)
                value_933 = _Cell(True)
                _roots.operands[-1].append(value_933)
                value_934 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_918, value_920, value_931, value_932, value_933)
                _roots.operands[-1].append(value_934)
                value_935 = _Cell(value_934)
                _roots.operands[-1].append(value_935)
                value_936 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_907, value_935)
            with _roots.heap.statement_context:
                value_937 = state.global_packages_client_ui_primitives_src_icons__4531c3e7ab.get()
                _roots.operands[-1].append(value_937)
                value_938 = _Cell(value_937)
                _roots.operands[-1].append(value_938)
                value_939 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_939)
                value_940 = _Cell("productIcon")
                _roots.operands[-1].append(value_940)
                value_941 = _Cell(2.0)
                _roots.operands[-1].append(value_941)
                value_942 = _Cell("")
                _roots.operands[-1].append(value_942)
                value_943 = _Cell(True)
                _roots.operands[-1].append(value_943)
                value_944 = _Cell(True)
                _roots.operands[-1].append(value_944)
                def value_945():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_945()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_946 = _roots.keep(value_945())
                value_947 = _Cell(value_946)
                _roots.operands[-1].append(value_947)
                value_948 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_939, value_940, value_941, value_942, value_943, value_944, value_947)
                _roots.operands[-1].append(value_948)
                value_949 = _Cell(value_948)
                _roots.operands[-1].append(value_949)
                value_950 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_950)
                value_951 = _Cell(value_950)
                _roots.operands[-1].append(value_951)
                with _roots.heap.scope_context:
                    try:
                        value_952 = "close-outline"
                        value_953 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_952,))
                        value_954 = _Cell(value_953)
                        value_955 = "regular"
                        value_956 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_955,))
                        value_957 = _Cell(value_956)
                        value_958 = _Vector([value_954, value_957], 2)
                        local_t2p_l16635_3e3f75f521_958 = _roots.bind(_Cell(value_958))
                    finally:
                        _roots.heap.poll()
                    value_960 = _roots.keep(local_t2p_l16635_3e3f75f521_958)
                    value_961 = _roots.keep(value_960)
                value_962 = _Cell(value_961)
                _roots.operands[-1].append(value_962)
                value_963 = _Cell("productIcon")
                _roots.operands[-1].append(value_963)
                value_964 = _Cell(True)
                _roots.operands[-1].append(value_964)
                value_965 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_949, value_951, value_962, value_963, value_964)
                _roots.operands[-1].append(value_965)
                value_966 = _Cell(value_965)
                _roots.operands[-1].append(value_966)
                value_967 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_938, value_966)
            with _roots.heap.statement_context:
                value_968 = state.global_packages_client_ui_primitives_src_icons__7a5effd066.get()
                _roots.operands[-1].append(value_968)
                value_969 = _Cell(value_968)
                _roots.operands[-1].append(value_969)
                value_970 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_970)
                value_971 = _Cell("productIcon")
                _roots.operands[-1].append(value_971)
                value_972 = _Cell(2.0)
                _roots.operands[-1].append(value_972)
                value_973 = _Cell("")
                _roots.operands[-1].append(value_973)
                value_974 = _Cell(True)
                _roots.operands[-1].append(value_974)
                value_975 = _Cell(True)
                _roots.operands[-1].append(value_975)
                def value_976():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_976()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_977 = _roots.keep(value_976())
                value_978 = _Cell(value_977)
                _roots.operands[-1].append(value_978)
                value_979 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_970, value_971, value_972, value_973, value_974, value_975, value_978)
                _roots.operands[-1].append(value_979)
                value_980 = _Cell(value_979)
                _roots.operands[-1].append(value_980)
                value_981 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_981)
                value_982 = _Cell(value_981)
                _roots.operands[-1].append(value_982)
                with _roots.heap.scope_context:
                    try:
                        value_983 = "close-outline"
                        value_984 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_983,))
                        value_985 = _Cell(value_984)
                        value_986 = "medium"
                        value_987 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_986,))
                        value_988 = _Cell(value_987)
                        value_989 = _Vector([value_985, value_988], 2)
                        local_t2p_l16636_aabdd00b5b_989 = _roots.bind(_Cell(value_989))
                    finally:
                        _roots.heap.poll()
                    value_991 = _roots.keep(local_t2p_l16636_aabdd00b5b_989)
                    value_992 = _roots.keep(value_991)
                value_993 = _Cell(value_992)
                _roots.operands[-1].append(value_993)
                value_994 = _Cell("productIcon")
                _roots.operands[-1].append(value_994)
                value_995 = _Cell(True)
                _roots.operands[-1].append(value_995)
                value_996 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_980, value_982, value_993, value_994, value_995)
                _roots.operands[-1].append(value_996)
                value_997 = _Cell(value_996)
                _roots.operands[-1].append(value_997)
                value_998 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_969, value_997)
            with _roots.heap.statement_context:
                value_999 = state.global_packages_client_ui_primitives_src_icons__cc37cc76c3.get()
                _roots.operands[-1].append(value_999)
                value_1000 = _Cell(value_999)
                _roots.operands[-1].append(value_1000)
                value_1001 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1001)
                value_1002 = _Cell("productIcon")
                _roots.operands[-1].append(value_1002)
                value_1003 = _Cell(2.0)
                _roots.operands[-1].append(value_1003)
                value_1004 = _Cell("")
                _roots.operands[-1].append(value_1004)
                value_1005 = _Cell(True)
                _roots.operands[-1].append(value_1005)
                value_1006 = _Cell(True)
                _roots.operands[-1].append(value_1006)
                def value_1007():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1007()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1008 = _roots.keep(value_1007())
                value_1009 = _Cell(value_1008)
                _roots.operands[-1].append(value_1009)
                value_1010 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1001, value_1002, value_1003, value_1004, value_1005, value_1006, value_1009)
                _roots.operands[-1].append(value_1010)
                value_1011 = _Cell(value_1010)
                _roots.operands[-1].append(value_1011)
                value_1012 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1012)
                value_1013 = _Cell(value_1012)
                _roots.operands[-1].append(value_1013)
                with _roots.heap.scope_context:
                    try:
                        value_1014 = "close-fill"
                        value_1015 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1014,))
                        value_1016 = _Cell(value_1015)
                        value_1017 = "regular"
                        value_1018 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1017,))
                        value_1019 = _Cell(value_1018)
                        value_1020 = _Vector([value_1016, value_1019], 2)
                        local_t2p_l16637_ac496ce1e8_1020 = _roots.bind(_Cell(value_1020))
                    finally:
                        _roots.heap.poll()
                    value_1022 = _roots.keep(local_t2p_l16637_ac496ce1e8_1020)
                    value_1023 = _roots.keep(value_1022)
                value_1024 = _Cell(value_1023)
                _roots.operands[-1].append(value_1024)
                value_1025 = _Cell("productIcon")
                _roots.operands[-1].append(value_1025)
                value_1026 = _Cell(True)
                _roots.operands[-1].append(value_1026)
                value_1027 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1011, value_1013, value_1024, value_1025, value_1026)
                _roots.operands[-1].append(value_1027)
                value_1028 = _Cell(value_1027)
                _roots.operands[-1].append(value_1028)
                value_1029 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1000, value_1028)
            with _roots.heap.statement_context:
                value_1030 = state.global_packages_client_ui_primitives_src_icons__a51639dc22.get()
                _roots.operands[-1].append(value_1030)
                value_1031 = _Cell(value_1030)
                _roots.operands[-1].append(value_1031)
                value_1032 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1032)
                value_1033 = _Cell("productIcon")
                _roots.operands[-1].append(value_1033)
                value_1034 = _Cell(2.0)
                _roots.operands[-1].append(value_1034)
                value_1035 = _Cell("")
                _roots.operands[-1].append(value_1035)
                value_1036 = _Cell(True)
                _roots.operands[-1].append(value_1036)
                value_1037 = _Cell(True)
                _roots.operands[-1].append(value_1037)
                def value_1038():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1038()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1039 = _roots.keep(value_1038())
                value_1040 = _Cell(value_1039)
                _roots.operands[-1].append(value_1040)
                value_1041 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1032, value_1033, value_1034, value_1035, value_1036, value_1037, value_1040)
                _roots.operands[-1].append(value_1041)
                value_1042 = _Cell(value_1041)
                _roots.operands[-1].append(value_1042)
                value_1043 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1043)
                value_1044 = _Cell(value_1043)
                _roots.operands[-1].append(value_1044)
                with _roots.heap.scope_context:
                    try:
                        value_1045 = "close-fill"
                        value_1046 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1045,))
                        value_1047 = _Cell(value_1046)
                        value_1048 = "medium"
                        value_1049 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1048,))
                        value_1050 = _Cell(value_1049)
                        value_1051 = _Vector([value_1047, value_1050], 2)
                        local_t2p_l16638_4c5d4a2760_1051 = _roots.bind(_Cell(value_1051))
                    finally:
                        _roots.heap.poll()
                    value_1053 = _roots.keep(local_t2p_l16638_4c5d4a2760_1051)
                    value_1054 = _roots.keep(value_1053)
                value_1055 = _Cell(value_1054)
                _roots.operands[-1].append(value_1055)
                value_1056 = _Cell("productIcon")
                _roots.operands[-1].append(value_1056)
                value_1057 = _Cell(True)
                _roots.operands[-1].append(value_1057)
                value_1058 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1042, value_1044, value_1055, value_1056, value_1057)
                _roots.operands[-1].append(value_1058)
                value_1059 = _Cell(value_1058)
                _roots.operands[-1].append(value_1059)
                value_1060 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1031, value_1059)
            with _roots.heap.statement_context:
                value_1061 = state.global_packages_client_ui_primitives_src_icons__139dc34ba7.get()
                _roots.operands[-1].append(value_1061)
                value_1062 = _Cell(value_1061)
                _roots.operands[-1].append(value_1062)
                value_1063 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1063)
                value_1064 = _Cell("productIcon")
                _roots.operands[-1].append(value_1064)
                value_1065 = _Cell(2.0)
                _roots.operands[-1].append(value_1065)
                value_1066 = _Cell("")
                _roots.operands[-1].append(value_1066)
                value_1067 = _Cell(True)
                _roots.operands[-1].append(value_1067)
                value_1068 = _Cell(True)
                _roots.operands[-1].append(value_1068)
                def value_1069():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1069()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1070 = _roots.keep(value_1069())
                value_1071 = _Cell(value_1070)
                _roots.operands[-1].append(value_1071)
                value_1072 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1063, value_1064, value_1065, value_1066, value_1067, value_1068, value_1071)
                _roots.operands[-1].append(value_1072)
                value_1073 = _Cell(value_1072)
                _roots.operands[-1].append(value_1073)
                value_1074 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1074)
                value_1075 = _Cell(value_1074)
                _roots.operands[-1].append(value_1075)
                with _roots.heap.scope_context:
                    try:
                        value_1076 = "close-circle-fill"
                        value_1077 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1076,))
                        value_1078 = _Cell(value_1077)
                        value_1079 = "regular"
                        value_1080 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1079,))
                        value_1081 = _Cell(value_1080)
                        value_1082 = _Vector([value_1078, value_1081], 2)
                        local_t2p_l16639_7d16c11afa_1082 = _roots.bind(_Cell(value_1082))
                    finally:
                        _roots.heap.poll()
                    value_1084 = _roots.keep(local_t2p_l16639_7d16c11afa_1082)
                    value_1085 = _roots.keep(value_1084)
                value_1086 = _Cell(value_1085)
                _roots.operands[-1].append(value_1086)
                value_1087 = _Cell("productIcon")
                _roots.operands[-1].append(value_1087)
                value_1088 = _Cell(True)
                _roots.operands[-1].append(value_1088)
                value_1089 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1073, value_1075, value_1086, value_1087, value_1088)
                _roots.operands[-1].append(value_1089)
                value_1090 = _Cell(value_1089)
                _roots.operands[-1].append(value_1090)
                value_1091 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1062, value_1090)
            with _roots.heap.statement_context:
                value_1092 = state.global_packages_client_ui_primitives_src_icons__63476bbf64.get()
                _roots.operands[-1].append(value_1092)
                value_1093 = _Cell(value_1092)
                _roots.operands[-1].append(value_1093)
                value_1094 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1094)
                value_1095 = _Cell("productIcon")
                _roots.operands[-1].append(value_1095)
                value_1096 = _Cell(2.0)
                _roots.operands[-1].append(value_1096)
                value_1097 = _Cell("")
                _roots.operands[-1].append(value_1097)
                value_1098 = _Cell(True)
                _roots.operands[-1].append(value_1098)
                value_1099 = _Cell(True)
                _roots.operands[-1].append(value_1099)
                def value_1100():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1100()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1101 = _roots.keep(value_1100())
                value_1102 = _Cell(value_1101)
                _roots.operands[-1].append(value_1102)
                value_1103 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1094, value_1095, value_1096, value_1097, value_1098, value_1099, value_1102)
                _roots.operands[-1].append(value_1103)
                value_1104 = _Cell(value_1103)
                _roots.operands[-1].append(value_1104)
                value_1105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1105)
                value_1106 = _Cell(value_1105)
                _roots.operands[-1].append(value_1106)
                with _roots.heap.scope_context:
                    try:
                        value_1107 = "close-circle-fill"
                        value_1108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1107,))
                        value_1109 = _Cell(value_1108)
                        value_1110 = "medium"
                        value_1111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1110,))
                        value_1112 = _Cell(value_1111)
                        value_1113 = _Vector([value_1109, value_1112], 2)
                        local_t2p_l16640_541bc25467_1113 = _roots.bind(_Cell(value_1113))
                    finally:
                        _roots.heap.poll()
                    value_1115 = _roots.keep(local_t2p_l16640_541bc25467_1113)
                    value_1116 = _roots.keep(value_1115)
                value_1117 = _Cell(value_1116)
                _roots.operands[-1].append(value_1117)
                value_1118 = _Cell("productIcon")
                _roots.operands[-1].append(value_1118)
                value_1119 = _Cell(True)
                _roots.operands[-1].append(value_1119)
                value_1120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1104, value_1106, value_1117, value_1118, value_1119)
                _roots.operands[-1].append(value_1120)
                value_1121 = _Cell(value_1120)
                _roots.operands[-1].append(value_1121)
                value_1122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1093, value_1121)
            with _roots.heap.statement_context:
                value_1123 = state.global_packages_client_ui_primitives_src_icons__4d8ab6feb6.get()
                _roots.operands[-1].append(value_1123)
                value_1124 = _Cell(value_1123)
                _roots.operands[-1].append(value_1124)
                value_1125 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1125)
                value_1126 = _Cell("productIcon")
                _roots.operands[-1].append(value_1126)
                value_1127 = _Cell(2.0)
                _roots.operands[-1].append(value_1127)
                value_1128 = _Cell("")
                _roots.operands[-1].append(value_1128)
                value_1129 = _Cell(True)
                _roots.operands[-1].append(value_1129)
                value_1130 = _Cell(True)
                _roots.operands[-1].append(value_1130)
                def value_1131():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1131()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1132 = _roots.keep(value_1131())
                value_1133 = _Cell(value_1132)
                _roots.operands[-1].append(value_1133)
                value_1134 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1125, value_1126, value_1127, value_1128, value_1129, value_1130, value_1133)
                _roots.operands[-1].append(value_1134)
                value_1135 = _Cell(value_1134)
                _roots.operands[-1].append(value_1135)
                value_1136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1136)
                value_1137 = _Cell(value_1136)
                _roots.operands[-1].append(value_1137)
                with _roots.heap.scope_context:
                    try:
                        value_1138 = "copy-outline"
                        value_1139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1138,))
                        value_1140 = _Cell(value_1139)
                        value_1141 = "regular"
                        value_1142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1141,))
                        value_1143 = _Cell(value_1142)
                        value_1144 = _Vector([value_1140, value_1143], 2)
                        local_t2p_l16641_b7c7f07cd4_1144 = _roots.bind(_Cell(value_1144))
                    finally:
                        _roots.heap.poll()
                    value_1146 = _roots.keep(local_t2p_l16641_b7c7f07cd4_1144)
                    value_1147 = _roots.keep(value_1146)
                value_1148 = _Cell(value_1147)
                _roots.operands[-1].append(value_1148)
                value_1149 = _Cell("productIcon")
                _roots.operands[-1].append(value_1149)
                value_1150 = _Cell(True)
                _roots.operands[-1].append(value_1150)
                value_1151 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1135, value_1137, value_1148, value_1149, value_1150)
                _roots.operands[-1].append(value_1151)
                value_1152 = _Cell(value_1151)
                _roots.operands[-1].append(value_1152)
                value_1153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1124, value_1152)
            with _roots.heap.statement_context:
                value_1154 = state.global_packages_client_ui_primitives_src_icons__3f15ebe9ed.get()
                _roots.operands[-1].append(value_1154)
                value_1155 = _Cell(value_1154)
                _roots.operands[-1].append(value_1155)
                value_1156 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1156)
                value_1157 = _Cell("productIcon")
                _roots.operands[-1].append(value_1157)
                value_1158 = _Cell(2.0)
                _roots.operands[-1].append(value_1158)
                value_1159 = _Cell("")
                _roots.operands[-1].append(value_1159)
                value_1160 = _Cell(True)
                _roots.operands[-1].append(value_1160)
                value_1161 = _Cell(True)
                _roots.operands[-1].append(value_1161)
                def value_1162():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1162()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1163 = _roots.keep(value_1162())
                value_1164 = _Cell(value_1163)
                _roots.operands[-1].append(value_1164)
                value_1165 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1156, value_1157, value_1158, value_1159, value_1160, value_1161, value_1164)
                _roots.operands[-1].append(value_1165)
                value_1166 = _Cell(value_1165)
                _roots.operands[-1].append(value_1166)
                value_1167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1167)
                value_1168 = _Cell(value_1167)
                _roots.operands[-1].append(value_1168)
                with _roots.heap.scope_context:
                    try:
                        value_1169 = "copy-outline"
                        value_1170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1169,))
                        value_1171 = _Cell(value_1170)
                        value_1172 = "medium"
                        value_1173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1172,))
                        value_1174 = _Cell(value_1173)
                        value_1175 = _Vector([value_1171, value_1174], 2)
                        local_t2p_l16642_df89934326_1175 = _roots.bind(_Cell(value_1175))
                    finally:
                        _roots.heap.poll()
                    value_1177 = _roots.keep(local_t2p_l16642_df89934326_1175)
                    value_1178 = _roots.keep(value_1177)
                value_1179 = _Cell(value_1178)
                _roots.operands[-1].append(value_1179)
                value_1180 = _Cell("productIcon")
                _roots.operands[-1].append(value_1180)
                value_1181 = _Cell(True)
                _roots.operands[-1].append(value_1181)
                value_1182 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1166, value_1168, value_1179, value_1180, value_1181)
                _roots.operands[-1].append(value_1182)
                value_1183 = _Cell(value_1182)
                _roots.operands[-1].append(value_1183)
                value_1184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1155, value_1183)
            with _roots.heap.statement_context:
                value_1185 = state.global_packages_client_ui_primitives_src_icons__f5806dfdbc.get()
                _roots.operands[-1].append(value_1185)
                value_1186 = _Cell(value_1185)
                _roots.operands[-1].append(value_1186)
                value_1187 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1187)
                value_1188 = _Cell("productIcon")
                _roots.operands[-1].append(value_1188)
                value_1189 = _Cell(2.0)
                _roots.operands[-1].append(value_1189)
                value_1190 = _Cell("")
                _roots.operands[-1].append(value_1190)
                value_1191 = _Cell(True)
                _roots.operands[-1].append(value_1191)
                value_1192 = _Cell(True)
                _roots.operands[-1].append(value_1192)
                def value_1193():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1193()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1194 = _roots.keep(value_1193())
                value_1195 = _Cell(value_1194)
                _roots.operands[-1].append(value_1195)
                value_1196 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1187, value_1188, value_1189, value_1190, value_1191, value_1192, value_1195)
                _roots.operands[-1].append(value_1196)
                value_1197 = _Cell(value_1196)
                _roots.operands[-1].append(value_1197)
                value_1198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1198)
                value_1199 = _Cell(value_1198)
                _roots.operands[-1].append(value_1199)
                with _roots.heap.scope_context:
                    try:
                        value_1200 = "refresh-outline"
                        value_1201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1200,))
                        value_1202 = _Cell(value_1201)
                        value_1203 = "regular"
                        value_1204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1203,))
                        value_1205 = _Cell(value_1204)
                        value_1206 = _Vector([value_1202, value_1205], 2)
                        local_t2p_l16643_aa62b2fc2e_1206 = _roots.bind(_Cell(value_1206))
                    finally:
                        _roots.heap.poll()
                    value_1208 = _roots.keep(local_t2p_l16643_aa62b2fc2e_1206)
                    value_1209 = _roots.keep(value_1208)
                value_1210 = _Cell(value_1209)
                _roots.operands[-1].append(value_1210)
                value_1211 = _Cell("productIcon")
                _roots.operands[-1].append(value_1211)
                value_1212 = _Cell(True)
                _roots.operands[-1].append(value_1212)
                value_1213 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1197, value_1199, value_1210, value_1211, value_1212)
                _roots.operands[-1].append(value_1213)
                value_1214 = _Cell(value_1213)
                _roots.operands[-1].append(value_1214)
                value_1215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1186, value_1214)
            with _roots.heap.statement_context:
                value_1216 = state.global_packages_client_ui_primitives_src_icons__ad4bf54d6a.get()
                _roots.operands[-1].append(value_1216)
                value_1217 = _Cell(value_1216)
                _roots.operands[-1].append(value_1217)
                value_1218 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1218)
                value_1219 = _Cell("productIcon")
                _roots.operands[-1].append(value_1219)
                value_1220 = _Cell(2.0)
                _roots.operands[-1].append(value_1220)
                value_1221 = _Cell("")
                _roots.operands[-1].append(value_1221)
                value_1222 = _Cell(True)
                _roots.operands[-1].append(value_1222)
                value_1223 = _Cell(True)
                _roots.operands[-1].append(value_1223)
                def value_1224():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1224()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1225 = _roots.keep(value_1224())
                value_1226 = _Cell(value_1225)
                _roots.operands[-1].append(value_1226)
                value_1227 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1218, value_1219, value_1220, value_1221, value_1222, value_1223, value_1226)
                _roots.operands[-1].append(value_1227)
                value_1228 = _Cell(value_1227)
                _roots.operands[-1].append(value_1228)
                value_1229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1229)
                value_1230 = _Cell(value_1229)
                _roots.operands[-1].append(value_1230)
                with _roots.heap.scope_context:
                    try:
                        value_1231 = "refresh-outline"
                        value_1232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1231,))
                        value_1233 = _Cell(value_1232)
                        value_1234 = "medium"
                        value_1235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1234,))
                        value_1236 = _Cell(value_1235)
                        value_1237 = _Vector([value_1233, value_1236], 2)
                        local_t2p_l16644_6c565288ed_1237 = _roots.bind(_Cell(value_1237))
                    finally:
                        _roots.heap.poll()
                    value_1239 = _roots.keep(local_t2p_l16644_6c565288ed_1237)
                    value_1240 = _roots.keep(value_1239)
                value_1241 = _Cell(value_1240)
                _roots.operands[-1].append(value_1241)
                value_1242 = _Cell("productIcon")
                _roots.operands[-1].append(value_1242)
                value_1243 = _Cell(True)
                _roots.operands[-1].append(value_1243)
                value_1244 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1228, value_1230, value_1241, value_1242, value_1243)
                _roots.operands[-1].append(value_1244)
                value_1245 = _Cell(value_1244)
                _roots.operands[-1].append(value_1245)
                value_1246 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1217, value_1245)
            with _roots.heap.statement_context:
                value_1247 = state.global_packages_client_ui_primitives_src_icons__e1a2c2b850.get()
                _roots.operands[-1].append(value_1247)
                value_1248 = _Cell(value_1247)
                _roots.operands[-1].append(value_1248)
                value_1249 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1249)
                value_1250 = _Cell("productIcon")
                _roots.operands[-1].append(value_1250)
                value_1251 = _Cell(2.0)
                _roots.operands[-1].append(value_1251)
                value_1252 = _Cell("")
                _roots.operands[-1].append(value_1252)
                value_1253 = _Cell(True)
                _roots.operands[-1].append(value_1253)
                value_1254 = _Cell(True)
                _roots.operands[-1].append(value_1254)
                def value_1255():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1255()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1256 = _roots.keep(value_1255())
                value_1257 = _Cell(value_1256)
                _roots.operands[-1].append(value_1257)
                value_1258 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1249, value_1250, value_1251, value_1252, value_1253, value_1254, value_1257)
                _roots.operands[-1].append(value_1258)
                value_1259 = _Cell(value_1258)
                _roots.operands[-1].append(value_1259)
                value_1260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1260)
                value_1261 = _Cell(value_1260)
                _roots.operands[-1].append(value_1261)
                with _roots.heap.scope_context:
                    try:
                        value_1262 = "like-outline"
                        value_1263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1262,))
                        value_1264 = _Cell(value_1263)
                        value_1265 = "regular"
                        value_1266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1265,))
                        value_1267 = _Cell(value_1266)
                        value_1268 = _Vector([value_1264, value_1267], 2)
                        local_t2p_l16645_28735db27b_1268 = _roots.bind(_Cell(value_1268))
                    finally:
                        _roots.heap.poll()
                    value_1270 = _roots.keep(local_t2p_l16645_28735db27b_1268)
                    value_1271 = _roots.keep(value_1270)
                value_1272 = _Cell(value_1271)
                _roots.operands[-1].append(value_1272)
                value_1273 = _Cell("productIcon")
                _roots.operands[-1].append(value_1273)
                value_1274 = _Cell(True)
                _roots.operands[-1].append(value_1274)
                value_1275 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1259, value_1261, value_1272, value_1273, value_1274)
                _roots.operands[-1].append(value_1275)
                value_1276 = _Cell(value_1275)
                _roots.operands[-1].append(value_1276)
                value_1277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1248, value_1276)
            with _roots.heap.statement_context:
                value_1278 = state.global_packages_client_ui_primitives_src_icons__8436eb402d.get()
                _roots.operands[-1].append(value_1278)
                value_1279 = _Cell(value_1278)
                _roots.operands[-1].append(value_1279)
                value_1280 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1280)
                value_1281 = _Cell("productIcon")
                _roots.operands[-1].append(value_1281)
                value_1282 = _Cell(2.0)
                _roots.operands[-1].append(value_1282)
                value_1283 = _Cell("")
                _roots.operands[-1].append(value_1283)
                value_1284 = _Cell(True)
                _roots.operands[-1].append(value_1284)
                value_1285 = _Cell(True)
                _roots.operands[-1].append(value_1285)
                def value_1286():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1286()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1287 = _roots.keep(value_1286())
                value_1288 = _Cell(value_1287)
                _roots.operands[-1].append(value_1288)
                value_1289 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1280, value_1281, value_1282, value_1283, value_1284, value_1285, value_1288)
                _roots.operands[-1].append(value_1289)
                value_1290 = _Cell(value_1289)
                _roots.operands[-1].append(value_1290)
                value_1291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1291)
                value_1292 = _Cell(value_1291)
                _roots.operands[-1].append(value_1292)
                with _roots.heap.scope_context:
                    try:
                        value_1293 = "like-outline"
                        value_1294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1293,))
                        value_1295 = _Cell(value_1294)
                        value_1296 = "medium"
                        value_1297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1296,))
                        value_1298 = _Cell(value_1297)
                        value_1299 = _Vector([value_1295, value_1298], 2)
                        local_t2p_l16646_e3f4a4122e_1299 = _roots.bind(_Cell(value_1299))
                    finally:
                        _roots.heap.poll()
                    value_1301 = _roots.keep(local_t2p_l16646_e3f4a4122e_1299)
                    value_1302 = _roots.keep(value_1301)
                value_1303 = _Cell(value_1302)
                _roots.operands[-1].append(value_1303)
                value_1304 = _Cell("productIcon")
                _roots.operands[-1].append(value_1304)
                value_1305 = _Cell(True)
                _roots.operands[-1].append(value_1305)
                value_1306 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1290, value_1292, value_1303, value_1304, value_1305)
                _roots.operands[-1].append(value_1306)
                value_1307 = _Cell(value_1306)
                _roots.operands[-1].append(value_1307)
                value_1308 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1279, value_1307)
            with _roots.heap.statement_context:
                value_1309 = state.global_packages_client_ui_primitives_src_icons__28263bc4af.get()
                _roots.operands[-1].append(value_1309)
                value_1310 = _Cell(value_1309)
                _roots.operands[-1].append(value_1310)
                value_1311 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1311)
                value_1312 = _Cell("productIcon")
                _roots.operands[-1].append(value_1312)
                value_1313 = _Cell(2.0)
                _roots.operands[-1].append(value_1313)
                value_1314 = _Cell("")
                _roots.operands[-1].append(value_1314)
                value_1315 = _Cell(True)
                _roots.operands[-1].append(value_1315)
                value_1316 = _Cell(True)
                _roots.operands[-1].append(value_1316)
                def value_1317():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1317()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1318 = _roots.keep(value_1317())
                value_1319 = _Cell(value_1318)
                _roots.operands[-1].append(value_1319)
                value_1320 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1311, value_1312, value_1313, value_1314, value_1315, value_1316, value_1319)
                _roots.operands[-1].append(value_1320)
                value_1321 = _Cell(value_1320)
                _roots.operands[-1].append(value_1321)
                value_1322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1322)
                value_1323 = _Cell(value_1322)
                _roots.operands[-1].append(value_1323)
                with _roots.heap.scope_context:
                    try:
                        value_1324 = "like-fill"
                        value_1325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1324,))
                        value_1326 = _Cell(value_1325)
                        value_1327 = "regular"
                        value_1328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1327,))
                        value_1329 = _Cell(value_1328)
                        value_1330 = _Vector([value_1326, value_1329], 2)
                        local_t2p_l16647_d25f97e306_1330 = _roots.bind(_Cell(value_1330))
                    finally:
                        _roots.heap.poll()
                    value_1332 = _roots.keep(local_t2p_l16647_d25f97e306_1330)
                    value_1333 = _roots.keep(value_1332)
                value_1334 = _Cell(value_1333)
                _roots.operands[-1].append(value_1334)
                value_1335 = _Cell("productIcon")
                _roots.operands[-1].append(value_1335)
                value_1336 = _Cell(True)
                _roots.operands[-1].append(value_1336)
                value_1337 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1321, value_1323, value_1334, value_1335, value_1336)
                _roots.operands[-1].append(value_1337)
                value_1338 = _Cell(value_1337)
                _roots.operands[-1].append(value_1338)
                value_1339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1310, value_1338)
            with _roots.heap.statement_context:
                value_1340 = state.global_packages_client_ui_primitives_src_icons__0e2134373c.get()
                _roots.operands[-1].append(value_1340)
                value_1341 = _Cell(value_1340)
                _roots.operands[-1].append(value_1341)
                value_1342 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1342)
                value_1343 = _Cell("productIcon")
                _roots.operands[-1].append(value_1343)
                value_1344 = _Cell(2.0)
                _roots.operands[-1].append(value_1344)
                value_1345 = _Cell("")
                _roots.operands[-1].append(value_1345)
                value_1346 = _Cell(True)
                _roots.operands[-1].append(value_1346)
                value_1347 = _Cell(True)
                _roots.operands[-1].append(value_1347)
                def value_1348():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1348()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1349 = _roots.keep(value_1348())
                value_1350 = _Cell(value_1349)
                _roots.operands[-1].append(value_1350)
                value_1351 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1342, value_1343, value_1344, value_1345, value_1346, value_1347, value_1350)
                _roots.operands[-1].append(value_1351)
                value_1352 = _Cell(value_1351)
                _roots.operands[-1].append(value_1352)
                value_1353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1353)
                value_1354 = _Cell(value_1353)
                _roots.operands[-1].append(value_1354)
                with _roots.heap.scope_context:
                    try:
                        value_1355 = "like-fill"
                        value_1356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1355,))
                        value_1357 = _Cell(value_1356)
                        value_1358 = "medium"
                        value_1359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1358,))
                        value_1360 = _Cell(value_1359)
                        value_1361 = _Vector([value_1357, value_1360], 2)
                        local_t2p_l16648_3e73962a65_1361 = _roots.bind(_Cell(value_1361))
                    finally:
                        _roots.heap.poll()
                    value_1363 = _roots.keep(local_t2p_l16648_3e73962a65_1361)
                    value_1364 = _roots.keep(value_1363)
                value_1365 = _Cell(value_1364)
                _roots.operands[-1].append(value_1365)
                value_1366 = _Cell("productIcon")
                _roots.operands[-1].append(value_1366)
                value_1367 = _Cell(True)
                _roots.operands[-1].append(value_1367)
                value_1368 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1352, value_1354, value_1365, value_1366, value_1367)
                _roots.operands[-1].append(value_1368)
                value_1369 = _Cell(value_1368)
                _roots.operands[-1].append(value_1369)
                value_1370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1341, value_1369)
            with _roots.heap.statement_context:
                value_1371 = state.global_packages_client_ui_primitives_src_icons__e426c613fc.get()
                _roots.operands[-1].append(value_1371)
                value_1372 = _Cell(value_1371)
                _roots.operands[-1].append(value_1372)
                value_1373 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1373)
                value_1374 = _Cell("productIcon")
                _roots.operands[-1].append(value_1374)
                value_1375 = _Cell(2.0)
                _roots.operands[-1].append(value_1375)
                value_1376 = _Cell("")
                _roots.operands[-1].append(value_1376)
                value_1377 = _Cell(True)
                _roots.operands[-1].append(value_1377)
                value_1378 = _Cell(True)
                _roots.operands[-1].append(value_1378)
                def value_1379():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1379()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1380 = _roots.keep(value_1379())
                value_1381 = _Cell(value_1380)
                _roots.operands[-1].append(value_1381)
                value_1382 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1373, value_1374, value_1375, value_1376, value_1377, value_1378, value_1381)
                _roots.operands[-1].append(value_1382)
                value_1383 = _Cell(value_1382)
                _roots.operands[-1].append(value_1383)
                value_1384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1384)
                value_1385 = _Cell(value_1384)
                _roots.operands[-1].append(value_1385)
                with _roots.heap.scope_context:
                    try:
                        value_1386 = "dislike-outline"
                        value_1387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1386,))
                        value_1388 = _Cell(value_1387)
                        value_1389 = "regular"
                        value_1390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1389,))
                        value_1391 = _Cell(value_1390)
                        value_1392 = _Vector([value_1388, value_1391], 2)
                        local_t2p_l16649_b7d4461859_1392 = _roots.bind(_Cell(value_1392))
                    finally:
                        _roots.heap.poll()
                    value_1394 = _roots.keep(local_t2p_l16649_b7d4461859_1392)
                    value_1395 = _roots.keep(value_1394)
                value_1396 = _Cell(value_1395)
                _roots.operands[-1].append(value_1396)
                value_1397 = _Cell("productIcon")
                _roots.operands[-1].append(value_1397)
                value_1398 = _Cell(True)
                _roots.operands[-1].append(value_1398)
                value_1399 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1383, value_1385, value_1396, value_1397, value_1398)
                _roots.operands[-1].append(value_1399)
                value_1400 = _Cell(value_1399)
                _roots.operands[-1].append(value_1400)
                value_1401 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1372, value_1400)
            with _roots.heap.statement_context:
                value_1402 = state.global_packages_client_ui_primitives_src_icons__1b97f350f4.get()
                _roots.operands[-1].append(value_1402)
                value_1403 = _Cell(value_1402)
                _roots.operands[-1].append(value_1403)
                value_1404 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1404)
                value_1405 = _Cell("productIcon")
                _roots.operands[-1].append(value_1405)
                value_1406 = _Cell(2.0)
                _roots.operands[-1].append(value_1406)
                value_1407 = _Cell("")
                _roots.operands[-1].append(value_1407)
                value_1408 = _Cell(True)
                _roots.operands[-1].append(value_1408)
                value_1409 = _Cell(True)
                _roots.operands[-1].append(value_1409)
                def value_1410():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1410()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1411 = _roots.keep(value_1410())
                value_1412 = _Cell(value_1411)
                _roots.operands[-1].append(value_1412)
                value_1413 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1404, value_1405, value_1406, value_1407, value_1408, value_1409, value_1412)
                _roots.operands[-1].append(value_1413)
                value_1414 = _Cell(value_1413)
                _roots.operands[-1].append(value_1414)
                value_1415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1415)
                value_1416 = _Cell(value_1415)
                _roots.operands[-1].append(value_1416)
                with _roots.heap.scope_context:
                    try:
                        value_1417 = "dislike-outline"
                        value_1418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1417,))
                        value_1419 = _Cell(value_1418)
                        value_1420 = "medium"
                        value_1421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1420,))
                        value_1422 = _Cell(value_1421)
                        value_1423 = _Vector([value_1419, value_1422], 2)
                        local_t2p_l16650_802bffb49b_1423 = _roots.bind(_Cell(value_1423))
                    finally:
                        _roots.heap.poll()
                    value_1425 = _roots.keep(local_t2p_l16650_802bffb49b_1423)
                    value_1426 = _roots.keep(value_1425)
                value_1427 = _Cell(value_1426)
                _roots.operands[-1].append(value_1427)
                value_1428 = _Cell("productIcon")
                _roots.operands[-1].append(value_1428)
                value_1429 = _Cell(True)
                _roots.operands[-1].append(value_1429)
                value_1430 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1414, value_1416, value_1427, value_1428, value_1429)
                _roots.operands[-1].append(value_1430)
                value_1431 = _Cell(value_1430)
                _roots.operands[-1].append(value_1431)
                value_1432 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1403, value_1431)
            with _roots.heap.statement_context:
                value_1433 = state.global_packages_client_ui_primitives_src_icons__cb6378fdef.get()
                _roots.operands[-1].append(value_1433)
                value_1434 = _Cell(value_1433)
                _roots.operands[-1].append(value_1434)
                value_1435 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1435)
                value_1436 = _Cell("productIcon")
                _roots.operands[-1].append(value_1436)
                value_1437 = _Cell(2.0)
                _roots.operands[-1].append(value_1437)
                value_1438 = _Cell("")
                _roots.operands[-1].append(value_1438)
                value_1439 = _Cell(True)
                _roots.operands[-1].append(value_1439)
                value_1440 = _Cell(True)
                _roots.operands[-1].append(value_1440)
                def value_1441():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1441()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1442 = _roots.keep(value_1441())
                value_1443 = _Cell(value_1442)
                _roots.operands[-1].append(value_1443)
                value_1444 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1435, value_1436, value_1437, value_1438, value_1439, value_1440, value_1443)
                _roots.operands[-1].append(value_1444)
                value_1445 = _Cell(value_1444)
                _roots.operands[-1].append(value_1445)
                value_1446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1446)
                value_1447 = _Cell(value_1446)
                _roots.operands[-1].append(value_1447)
                with _roots.heap.scope_context:
                    try:
                        value_1448 = "dislike-fill"
                        value_1449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1448,))
                        value_1450 = _Cell(value_1449)
                        value_1451 = "regular"
                        value_1452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1451,))
                        value_1453 = _Cell(value_1452)
                        value_1454 = _Vector([value_1450, value_1453], 2)
                        local_t2p_l16651_34e44fc453_1454 = _roots.bind(_Cell(value_1454))
                    finally:
                        _roots.heap.poll()
                    value_1456 = _roots.keep(local_t2p_l16651_34e44fc453_1454)
                    value_1457 = _roots.keep(value_1456)
                value_1458 = _Cell(value_1457)
                _roots.operands[-1].append(value_1458)
                value_1459 = _Cell("productIcon")
                _roots.operands[-1].append(value_1459)
                value_1460 = _Cell(True)
                _roots.operands[-1].append(value_1460)
                value_1461 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1445, value_1447, value_1458, value_1459, value_1460)
                _roots.operands[-1].append(value_1461)
                value_1462 = _Cell(value_1461)
                _roots.operands[-1].append(value_1462)
                value_1463 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1434, value_1462)
            with _roots.heap.statement_context:
                value_1464 = state.global_packages_client_ui_primitives_src_icons__f372074b23.get()
                _roots.operands[-1].append(value_1464)
                value_1465 = _Cell(value_1464)
                _roots.operands[-1].append(value_1465)
                value_1466 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1466)
                value_1467 = _Cell("productIcon")
                _roots.operands[-1].append(value_1467)
                value_1468 = _Cell(2.0)
                _roots.operands[-1].append(value_1468)
                value_1469 = _Cell("")
                _roots.operands[-1].append(value_1469)
                value_1470 = _Cell(True)
                _roots.operands[-1].append(value_1470)
                value_1471 = _Cell(True)
                _roots.operands[-1].append(value_1471)
                def value_1472():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1472()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1473 = _roots.keep(value_1472())
                value_1474 = _Cell(value_1473)
                _roots.operands[-1].append(value_1474)
                value_1475 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1466, value_1467, value_1468, value_1469, value_1470, value_1471, value_1474)
                _roots.operands[-1].append(value_1475)
                value_1476 = _Cell(value_1475)
                _roots.operands[-1].append(value_1476)
                value_1477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1477)
                value_1478 = _Cell(value_1477)
                _roots.operands[-1].append(value_1478)
                with _roots.heap.scope_context:
                    try:
                        value_1479 = "dislike-fill"
                        value_1480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1479,))
                        value_1481 = _Cell(value_1480)
                        value_1482 = "medium"
                        value_1483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1482,))
                        value_1484 = _Cell(value_1483)
                        value_1485 = _Vector([value_1481, value_1484], 2)
                        local_t2p_l16652_8cbf1f86c7_1485 = _roots.bind(_Cell(value_1485))
                    finally:
                        _roots.heap.poll()
                    value_1487 = _roots.keep(local_t2p_l16652_8cbf1f86c7_1485)
                    value_1488 = _roots.keep(value_1487)
                value_1489 = _Cell(value_1488)
                _roots.operands[-1].append(value_1489)
                value_1490 = _Cell("productIcon")
                _roots.operands[-1].append(value_1490)
                value_1491 = _Cell(True)
                _roots.operands[-1].append(value_1491)
                value_1492 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1476, value_1478, value_1489, value_1490, value_1491)
                _roots.operands[-1].append(value_1492)
                value_1493 = _Cell(value_1492)
                _roots.operands[-1].append(value_1493)
                value_1494 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1465, value_1493)
            with _roots.heap.statement_context:
                value_1495 = state.global_packages_client_ui_primitives_src_icons__a372ea4c4b.get()
                _roots.operands[-1].append(value_1495)
                value_1496 = _Cell(value_1495)
                _roots.operands[-1].append(value_1496)
                value_1497 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1497)
                value_1498 = _Cell("productIcon")
                _roots.operands[-1].append(value_1498)
                value_1499 = _Cell(2.0)
                _roots.operands[-1].append(value_1499)
                value_1500 = _Cell("")
                _roots.operands[-1].append(value_1500)
                value_1501 = _Cell(True)
                _roots.operands[-1].append(value_1501)
                value_1502 = _Cell(True)
                _roots.operands[-1].append(value_1502)
                def value_1503():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1503()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1504 = _roots.keep(value_1503())
                value_1505 = _Cell(value_1504)
                _roots.operands[-1].append(value_1505)
                value_1506 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1497, value_1498, value_1499, value_1500, value_1501, value_1502, value_1505)
                _roots.operands[-1].append(value_1506)
                value_1507 = _Cell(value_1506)
                _roots.operands[-1].append(value_1507)
                value_1508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1508)
                value_1509 = _Cell(value_1508)
                _roots.operands[-1].append(value_1509)
                with _roots.heap.scope_context:
                    try:
                        value_1510 = "share-outline"
                        value_1511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1510,))
                        value_1512 = _Cell(value_1511)
                        value_1513 = "regular"
                        value_1514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1513,))
                        value_1515 = _Cell(value_1514)
                        value_1516 = _Vector([value_1512, value_1515], 2)
                        local_t2p_l16653_e50ee71ddc_1516 = _roots.bind(_Cell(value_1516))
                    finally:
                        _roots.heap.poll()
                    value_1518 = _roots.keep(local_t2p_l16653_e50ee71ddc_1516)
                    value_1519 = _roots.keep(value_1518)
                value_1520 = _Cell(value_1519)
                _roots.operands[-1].append(value_1520)
                value_1521 = _Cell("productIcon")
                _roots.operands[-1].append(value_1521)
                value_1522 = _Cell(True)
                _roots.operands[-1].append(value_1522)
                value_1523 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1507, value_1509, value_1520, value_1521, value_1522)
                _roots.operands[-1].append(value_1523)
                value_1524 = _Cell(value_1523)
                _roots.operands[-1].append(value_1524)
                value_1525 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1496, value_1524)
            with _roots.heap.statement_context:
                value_1526 = state.global_packages_client_ui_primitives_src_icons__eb73171b23.get()
                _roots.operands[-1].append(value_1526)
                value_1527 = _Cell(value_1526)
                _roots.operands[-1].append(value_1527)
                value_1528 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1528)
                value_1529 = _Cell("productIcon")
                _roots.operands[-1].append(value_1529)
                value_1530 = _Cell(2.0)
                _roots.operands[-1].append(value_1530)
                value_1531 = _Cell("")
                _roots.operands[-1].append(value_1531)
                value_1532 = _Cell(True)
                _roots.operands[-1].append(value_1532)
                value_1533 = _Cell(True)
                _roots.operands[-1].append(value_1533)
                def value_1534():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1534()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1535 = _roots.keep(value_1534())
                value_1536 = _Cell(value_1535)
                _roots.operands[-1].append(value_1536)
                value_1537 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1528, value_1529, value_1530, value_1531, value_1532, value_1533, value_1536)
                _roots.operands[-1].append(value_1537)
                value_1538 = _Cell(value_1537)
                _roots.operands[-1].append(value_1538)
                value_1539 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1539)
                value_1540 = _Cell(value_1539)
                _roots.operands[-1].append(value_1540)
                with _roots.heap.scope_context:
                    try:
                        value_1541 = "share-outline"
                        value_1542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1541,))
                        value_1543 = _Cell(value_1542)
                        value_1544 = "medium"
                        value_1545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1544,))
                        value_1546 = _Cell(value_1545)
                        value_1547 = _Vector([value_1543, value_1546], 2)
                        local_t2p_l16654_32431a1c5a_1547 = _roots.bind(_Cell(value_1547))
                    finally:
                        _roots.heap.poll()
                    value_1549 = _roots.keep(local_t2p_l16654_32431a1c5a_1547)
                    value_1550 = _roots.keep(value_1549)
                value_1551 = _Cell(value_1550)
                _roots.operands[-1].append(value_1551)
                value_1552 = _Cell("productIcon")
                _roots.operands[-1].append(value_1552)
                value_1553 = _Cell(True)
                _roots.operands[-1].append(value_1553)
                value_1554 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1538, value_1540, value_1551, value_1552, value_1553)
                _roots.operands[-1].append(value_1554)
                value_1555 = _Cell(value_1554)
                _roots.operands[-1].append(value_1555)
                value_1556 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1527, value_1555)
            with _roots.heap.statement_context:
                value_1557 = state.global_packages_client_ui_primitives_src_icons__4ae5917515.get()
                _roots.operands[-1].append(value_1557)
                value_1558 = _Cell(value_1557)
                _roots.operands[-1].append(value_1558)
                value_1559 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1559)
                value_1560 = _Cell("productIcon")
                _roots.operands[-1].append(value_1560)
                value_1561 = _Cell(2.0)
                _roots.operands[-1].append(value_1561)
                value_1562 = _Cell("")
                _roots.operands[-1].append(value_1562)
                value_1563 = _Cell(True)
                _roots.operands[-1].append(value_1563)
                value_1564 = _Cell(True)
                _roots.operands[-1].append(value_1564)
                def value_1565():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1565()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1566 = _roots.keep(value_1565())
                value_1567 = _Cell(value_1566)
                _roots.operands[-1].append(value_1567)
                value_1568 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1559, value_1560, value_1561, value_1562, value_1563, value_1564, value_1567)
                _roots.operands[-1].append(value_1568)
                value_1569 = _Cell(value_1568)
                _roots.operands[-1].append(value_1569)
                value_1570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1570)
                value_1571 = _Cell(value_1570)
                _roots.operands[-1].append(value_1571)
                with _roots.heap.scope_context:
                    try:
                        value_1572 = "deliver-doc"
                        value_1573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1572,))
                        value_1574 = _Cell(value_1573)
                        value_1575 = "regular"
                        value_1576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1575,))
                        value_1577 = _Cell(value_1576)
                        value_1578 = _Vector([value_1574, value_1577], 2)
                        local_t2p_l16655_bc887ddcd9_1578 = _roots.bind(_Cell(value_1578))
                    finally:
                        _roots.heap.poll()
                    value_1580 = _roots.keep(local_t2p_l16655_bc887ddcd9_1578)
                    value_1581 = _roots.keep(value_1580)
                value_1582 = _Cell(value_1581)
                _roots.operands[-1].append(value_1582)
                value_1583 = _Cell("productIcon")
                _roots.operands[-1].append(value_1583)
                value_1584 = _Cell(True)
                _roots.operands[-1].append(value_1584)
                value_1585 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1569, value_1571, value_1582, value_1583, value_1584)
                _roots.operands[-1].append(value_1585)
                value_1586 = _Cell(value_1585)
                _roots.operands[-1].append(value_1586)
                value_1587 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1558, value_1586)
            with _roots.heap.statement_context:
                value_1588 = state.global_packages_client_ui_primitives_src_icons__8ea2b1e837.get()
                _roots.operands[-1].append(value_1588)
                value_1589 = _Cell(value_1588)
                _roots.operands[-1].append(value_1589)
                value_1590 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1590)
                value_1591 = _Cell("productIcon")
                _roots.operands[-1].append(value_1591)
                value_1592 = _Cell(2.0)
                _roots.operands[-1].append(value_1592)
                value_1593 = _Cell("")
                _roots.operands[-1].append(value_1593)
                value_1594 = _Cell(True)
                _roots.operands[-1].append(value_1594)
                value_1595 = _Cell(True)
                _roots.operands[-1].append(value_1595)
                def value_1596():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1596()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1597 = _roots.keep(value_1596())
                value_1598 = _Cell(value_1597)
                _roots.operands[-1].append(value_1598)
                value_1599 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1590, value_1591, value_1592, value_1593, value_1594, value_1595, value_1598)
                _roots.operands[-1].append(value_1599)
                value_1600 = _Cell(value_1599)
                _roots.operands[-1].append(value_1600)
                value_1601 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1601)
                value_1602 = _Cell(value_1601)
                _roots.operands[-1].append(value_1602)
                with _roots.heap.scope_context:
                    try:
                        value_1603 = "deliver-doc"
                        value_1604 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1603,))
                        value_1605 = _Cell(value_1604)
                        value_1606 = "medium"
                        value_1607 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1606,))
                        value_1608 = _Cell(value_1607)
                        value_1609 = _Vector([value_1605, value_1608], 2)
                        local_t2p_l16656_0f1ec27dce_1609 = _roots.bind(_Cell(value_1609))
                    finally:
                        _roots.heap.poll()
                    value_1611 = _roots.keep(local_t2p_l16656_0f1ec27dce_1609)
                    value_1612 = _roots.keep(value_1611)
                value_1613 = _Cell(value_1612)
                _roots.operands[-1].append(value_1613)
                value_1614 = _Cell("productIcon")
                _roots.operands[-1].append(value_1614)
                value_1615 = _Cell(True)
                _roots.operands[-1].append(value_1615)
                value_1616 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1600, value_1602, value_1613, value_1614, value_1615)
                _roots.operands[-1].append(value_1616)
                value_1617 = _Cell(value_1616)
                _roots.operands[-1].append(value_1617)
                value_1618 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1589, value_1617)
            with _roots.heap.statement_context:
                value_1619 = state.global_packages_client_ui_primitives_src_icons__926ab66a35.get()
                _roots.operands[-1].append(value_1619)
                value_1620 = _Cell(value_1619)
                _roots.operands[-1].append(value_1620)
                value_1621 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1621)
                value_1622 = _Cell("productIcon")
                _roots.operands[-1].append(value_1622)
                value_1623 = _Cell(2.0)
                _roots.operands[-1].append(value_1623)
                value_1624 = _Cell("")
                _roots.operands[-1].append(value_1624)
                value_1625 = _Cell(True)
                _roots.operands[-1].append(value_1625)
                value_1626 = _Cell(True)
                _roots.operands[-1].append(value_1626)
                def value_1627():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1627()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1628 = _roots.keep(value_1627())
                value_1629 = _Cell(value_1628)
                _roots.operands[-1].append(value_1629)
                value_1630 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1621, value_1622, value_1623, value_1624, value_1625, value_1626, value_1629)
                _roots.operands[-1].append(value_1630)
                value_1631 = _Cell(value_1630)
                _roots.operands[-1].append(value_1631)
                value_1632 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1632)
                value_1633 = _Cell(value_1632)
                _roots.operands[-1].append(value_1633)
                with _roots.heap.scope_context:
                    try:
                        value_1634 = "edit-outline"
                        value_1635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1634,))
                        value_1636 = _Cell(value_1635)
                        value_1637 = "regular"
                        value_1638 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1637,))
                        value_1639 = _Cell(value_1638)
                        value_1640 = _Vector([value_1636, value_1639], 2)
                        local_t2p_l16657_9b7a600d12_1640 = _roots.bind(_Cell(value_1640))
                    finally:
                        _roots.heap.poll()
                    value_1642 = _roots.keep(local_t2p_l16657_9b7a600d12_1640)
                    value_1643 = _roots.keep(value_1642)
                value_1644 = _Cell(value_1643)
                _roots.operands[-1].append(value_1644)
                value_1645 = _Cell("productIcon")
                _roots.operands[-1].append(value_1645)
                value_1646 = _Cell(True)
                _roots.operands[-1].append(value_1646)
                value_1647 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1631, value_1633, value_1644, value_1645, value_1646)
                _roots.operands[-1].append(value_1647)
                value_1648 = _Cell(value_1647)
                _roots.operands[-1].append(value_1648)
                value_1649 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1620, value_1648)
            with _roots.heap.statement_context:
                value_1650 = state.global_packages_client_ui_primitives_src_icons__e79422bd82.get()
                _roots.operands[-1].append(value_1650)
                value_1651 = _Cell(value_1650)
                _roots.operands[-1].append(value_1651)
                value_1652 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1652)
                value_1653 = _Cell("productIcon")
                _roots.operands[-1].append(value_1653)
                value_1654 = _Cell(2.0)
                _roots.operands[-1].append(value_1654)
                value_1655 = _Cell("")
                _roots.operands[-1].append(value_1655)
                value_1656 = _Cell(True)
                _roots.operands[-1].append(value_1656)
                value_1657 = _Cell(True)
                _roots.operands[-1].append(value_1657)
                def value_1658():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1658()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1659 = _roots.keep(value_1658())
                value_1660 = _Cell(value_1659)
                _roots.operands[-1].append(value_1660)
                value_1661 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1652, value_1653, value_1654, value_1655, value_1656, value_1657, value_1660)
                _roots.operands[-1].append(value_1661)
                value_1662 = _Cell(value_1661)
                _roots.operands[-1].append(value_1662)
                value_1663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1663)
                value_1664 = _Cell(value_1663)
                _roots.operands[-1].append(value_1664)
                with _roots.heap.scope_context:
                    try:
                        value_1665 = "edit-outline"
                        value_1666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1665,))
                        value_1667 = _Cell(value_1666)
                        value_1668 = "medium"
                        value_1669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1668,))
                        value_1670 = _Cell(value_1669)
                        value_1671 = _Vector([value_1667, value_1670], 2)
                        local_t2p_l16658_e83db2287e_1671 = _roots.bind(_Cell(value_1671))
                    finally:
                        _roots.heap.poll()
                    value_1673 = _roots.keep(local_t2p_l16658_e83db2287e_1671)
                    value_1674 = _roots.keep(value_1673)
                value_1675 = _Cell(value_1674)
                _roots.operands[-1].append(value_1675)
                value_1676 = _Cell("productIcon")
                _roots.operands[-1].append(value_1676)
                value_1677 = _Cell(True)
                _roots.operands[-1].append(value_1677)
                value_1678 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1662, value_1664, value_1675, value_1676, value_1677)
                _roots.operands[-1].append(value_1678)
                value_1679 = _Cell(value_1678)
                _roots.operands[-1].append(value_1679)
                value_1680 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1651, value_1679)
            with _roots.heap.statement_context:
                value_1681 = state.global_packages_client_ui_primitives_src_icons__4835a3cdd0.get()
                _roots.operands[-1].append(value_1681)
                value_1682 = _Cell(value_1681)
                _roots.operands[-1].append(value_1682)
                value_1683 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1683)
                value_1684 = _Cell("productIcon")
                _roots.operands[-1].append(value_1684)
                value_1685 = _Cell(2.0)
                _roots.operands[-1].append(value_1685)
                value_1686 = _Cell("")
                _roots.operands[-1].append(value_1686)
                value_1687 = _Cell(True)
                _roots.operands[-1].append(value_1687)
                value_1688 = _Cell(True)
                _roots.operands[-1].append(value_1688)
                def value_1689():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1689()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1690 = _roots.keep(value_1689())
                value_1691 = _Cell(value_1690)
                _roots.operands[-1].append(value_1691)
                value_1692 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1683, value_1684, value_1685, value_1686, value_1687, value_1688, value_1691)
                _roots.operands[-1].append(value_1692)
                value_1693 = _Cell(value_1692)
                _roots.operands[-1].append(value_1693)
                value_1694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1694)
                value_1695 = _Cell(value_1694)
                _roots.operands[-1].append(value_1695)
                with _roots.heap.scope_context:
                    try:
                        value_1696 = "think-outline"
                        value_1697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1696,))
                        value_1698 = _Cell(value_1697)
                        value_1699 = "regular"
                        value_1700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1699,))
                        value_1701 = _Cell(value_1700)
                        value_1702 = _Vector([value_1698, value_1701], 2)
                        local_t2p_l16659_a1ca3ee36a_1702 = _roots.bind(_Cell(value_1702))
                    finally:
                        _roots.heap.poll()
                    value_1704 = _roots.keep(local_t2p_l16659_a1ca3ee36a_1702)
                    value_1705 = _roots.keep(value_1704)
                value_1706 = _Cell(value_1705)
                _roots.operands[-1].append(value_1706)
                value_1707 = _Cell("productIcon")
                _roots.operands[-1].append(value_1707)
                value_1708 = _Cell(True)
                _roots.operands[-1].append(value_1708)
                value_1709 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1693, value_1695, value_1706, value_1707, value_1708)
                _roots.operands[-1].append(value_1709)
                value_1710 = _Cell(value_1709)
                _roots.operands[-1].append(value_1710)
                value_1711 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1682, value_1710)
            with _roots.heap.statement_context:
                value_1712 = state.global_packages_client_ui_primitives_src_icons__8d50828ca4.get()
                _roots.operands[-1].append(value_1712)
                value_1713 = _Cell(value_1712)
                _roots.operands[-1].append(value_1713)
                value_1714 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1714)
                value_1715 = _Cell("productIcon")
                _roots.operands[-1].append(value_1715)
                value_1716 = _Cell(2.0)
                _roots.operands[-1].append(value_1716)
                value_1717 = _Cell("")
                _roots.operands[-1].append(value_1717)
                value_1718 = _Cell(True)
                _roots.operands[-1].append(value_1718)
                value_1719 = _Cell(True)
                _roots.operands[-1].append(value_1719)
                def value_1720():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1720()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1721 = _roots.keep(value_1720())
                value_1722 = _Cell(value_1721)
                _roots.operands[-1].append(value_1722)
                value_1723 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1714, value_1715, value_1716, value_1717, value_1718, value_1719, value_1722)
                _roots.operands[-1].append(value_1723)
                value_1724 = _Cell(value_1723)
                _roots.operands[-1].append(value_1724)
                value_1725 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1725)
                value_1726 = _Cell(value_1725)
                _roots.operands[-1].append(value_1726)
                with _roots.heap.scope_context:
                    try:
                        value_1727 = "think-outline"
                        value_1728 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1727,))
                        value_1729 = _Cell(value_1728)
                        value_1730 = "medium"
                        value_1731 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1730,))
                        value_1732 = _Cell(value_1731)
                        value_1733 = _Vector([value_1729, value_1732], 2)
                        local_t2p_l16660_7d1b91e414_1733 = _roots.bind(_Cell(value_1733))
                    finally:
                        _roots.heap.poll()
                    value_1735 = _roots.keep(local_t2p_l16660_7d1b91e414_1733)
                    value_1736 = _roots.keep(value_1735)
                value_1737 = _Cell(value_1736)
                _roots.operands[-1].append(value_1737)
                value_1738 = _Cell("productIcon")
                _roots.operands[-1].append(value_1738)
                value_1739 = _Cell(True)
                _roots.operands[-1].append(value_1739)
                value_1740 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1724, value_1726, value_1737, value_1738, value_1739)
                _roots.operands[-1].append(value_1740)
                value_1741 = _Cell(value_1740)
                _roots.operands[-1].append(value_1741)
                value_1742 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1713, value_1741)
            with _roots.heap.statement_context:
                value_1743 = state.global_packages_client_ui_primitives_src_icons__2bb94e7889.get()
                _roots.operands[-1].append(value_1743)
                value_1744 = _Cell(value_1743)
                _roots.operands[-1].append(value_1744)
                value_1745 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1745)
                value_1746 = _Cell("productIcon")
                _roots.operands[-1].append(value_1746)
                value_1747 = _Cell(2.0)
                _roots.operands[-1].append(value_1747)
                value_1748 = _Cell("")
                _roots.operands[-1].append(value_1748)
                value_1749 = _Cell(True)
                _roots.operands[-1].append(value_1749)
                value_1750 = _Cell(True)
                _roots.operands[-1].append(value_1750)
                def value_1751():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1751()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1752 = _roots.keep(value_1751())
                value_1753 = _Cell(value_1752)
                _roots.operands[-1].append(value_1753)
                value_1754 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1745, value_1746, value_1747, value_1748, value_1749, value_1750, value_1753)
                _roots.operands[-1].append(value_1754)
                value_1755 = _Cell(value_1754)
                _roots.operands[-1].append(value_1755)
                value_1756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1756)
                value_1757 = _Cell(value_1756)
                _roots.operands[-1].append(value_1757)
                with _roots.heap.scope_context:
                    try:
                        value_1758 = "agent-preset-outline"
                        value_1759 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1758,))
                        value_1760 = _Cell(value_1759)
                        value_1761 = "regular"
                        value_1762 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1761,))
                        value_1763 = _Cell(value_1762)
                        value_1764 = _Vector([value_1760, value_1763], 2)
                        local_t2p_l16661_1f5b0adfb7_1764 = _roots.bind(_Cell(value_1764))
                    finally:
                        _roots.heap.poll()
                    value_1766 = _roots.keep(local_t2p_l16661_1f5b0adfb7_1764)
                    value_1767 = _roots.keep(value_1766)
                value_1768 = _Cell(value_1767)
                _roots.operands[-1].append(value_1768)
                value_1769 = _Cell("productIcon")
                _roots.operands[-1].append(value_1769)
                value_1770 = _Cell(True)
                _roots.operands[-1].append(value_1770)
                value_1771 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1755, value_1757, value_1768, value_1769, value_1770)
                _roots.operands[-1].append(value_1771)
                value_1772 = _Cell(value_1771)
                _roots.operands[-1].append(value_1772)
                value_1773 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1744, value_1772)
            with _roots.heap.statement_context:
                value_1774 = state.global_packages_client_ui_primitives_src_icons__2631e16973.get()
                _roots.operands[-1].append(value_1774)
                value_1775 = _Cell(value_1774)
                _roots.operands[-1].append(value_1775)
                value_1776 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1776)
                value_1777 = _Cell("productIcon")
                _roots.operands[-1].append(value_1777)
                value_1778 = _Cell(2.0)
                _roots.operands[-1].append(value_1778)
                value_1779 = _Cell("")
                _roots.operands[-1].append(value_1779)
                value_1780 = _Cell(True)
                _roots.operands[-1].append(value_1780)
                value_1781 = _Cell(True)
                _roots.operands[-1].append(value_1781)
                def value_1782():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1782()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1783 = _roots.keep(value_1782())
                value_1784 = _Cell(value_1783)
                _roots.operands[-1].append(value_1784)
                value_1785 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1776, value_1777, value_1778, value_1779, value_1780, value_1781, value_1784)
                _roots.operands[-1].append(value_1785)
                value_1786 = _Cell(value_1785)
                _roots.operands[-1].append(value_1786)
                value_1787 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1787)
                value_1788 = _Cell(value_1787)
                _roots.operands[-1].append(value_1788)
                with _roots.heap.scope_context:
                    try:
                        value_1789 = "agent-preset-outline"
                        value_1790 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1789,))
                        value_1791 = _Cell(value_1790)
                        value_1792 = "medium"
                        value_1793 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1792,))
                        value_1794 = _Cell(value_1793)
                        value_1795 = _Vector([value_1791, value_1794], 2)
                        local_t2p_l16662_4e90753a65_1795 = _roots.bind(_Cell(value_1795))
                    finally:
                        _roots.heap.poll()
                    value_1797 = _roots.keep(local_t2p_l16662_4e90753a65_1795)
                    value_1798 = _roots.keep(value_1797)
                value_1799 = _Cell(value_1798)
                _roots.operands[-1].append(value_1799)
                value_1800 = _Cell("productIcon")
                _roots.operands[-1].append(value_1800)
                value_1801 = _Cell(True)
                _roots.operands[-1].append(value_1801)
                value_1802 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1786, value_1788, value_1799, value_1800, value_1801)
                _roots.operands[-1].append(value_1802)
                value_1803 = _Cell(value_1802)
                _roots.operands[-1].append(value_1803)
                value_1804 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1775, value_1803)
            with _roots.heap.statement_context:
                value_1805 = state.global_packages_client_ui_primitives_src_icons__f8e044c48b.get()
                _roots.operands[-1].append(value_1805)
                value_1806 = _Cell(value_1805)
                _roots.operands[-1].append(value_1806)
                value_1807 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1807)
                value_1808 = _Cell("productIcon")
                _roots.operands[-1].append(value_1808)
                value_1809 = _Cell(2.0)
                _roots.operands[-1].append(value_1809)
                value_1810 = _Cell("")
                _roots.operands[-1].append(value_1810)
                value_1811 = _Cell(True)
                _roots.operands[-1].append(value_1811)
                value_1812 = _Cell(True)
                _roots.operands[-1].append(value_1812)
                def value_1813():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1813()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1814 = _roots.keep(value_1813())
                value_1815 = _Cell(value_1814)
                _roots.operands[-1].append(value_1815)
                value_1816 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1807, value_1808, value_1809, value_1810, value_1811, value_1812, value_1815)
                _roots.operands[-1].append(value_1816)
                value_1817 = _Cell(value_1816)
                _roots.operands[-1].append(value_1817)
                value_1818 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1818)
                value_1819 = _Cell(value_1818)
                _roots.operands[-1].append(value_1819)
                with _roots.heap.scope_context:
                    try:
                        value_1820 = "browse-outline"
                        value_1821 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1820,))
                        value_1822 = _Cell(value_1821)
                        value_1823 = "regular"
                        value_1824 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1823,))
                        value_1825 = _Cell(value_1824)
                        value_1826 = _Vector([value_1822, value_1825], 2)
                        local_t2p_l16663_be5d336861_1826 = _roots.bind(_Cell(value_1826))
                    finally:
                        _roots.heap.poll()
                    value_1828 = _roots.keep(local_t2p_l16663_be5d336861_1826)
                    value_1829 = _roots.keep(value_1828)
                value_1830 = _Cell(value_1829)
                _roots.operands[-1].append(value_1830)
                value_1831 = _Cell("productIcon")
                _roots.operands[-1].append(value_1831)
                value_1832 = _Cell(True)
                _roots.operands[-1].append(value_1832)
                value_1833 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1817, value_1819, value_1830, value_1831, value_1832)
                _roots.operands[-1].append(value_1833)
                value_1834 = _Cell(value_1833)
                _roots.operands[-1].append(value_1834)
                value_1835 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1806, value_1834)
            with _roots.heap.statement_context:
                value_1836 = state.global_packages_client_ui_primitives_src_icons__9d395b9714.get()
                _roots.operands[-1].append(value_1836)
                value_1837 = _Cell(value_1836)
                _roots.operands[-1].append(value_1837)
                value_1838 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1838)
                value_1839 = _Cell("productIcon")
                _roots.operands[-1].append(value_1839)
                value_1840 = _Cell(2.0)
                _roots.operands[-1].append(value_1840)
                value_1841 = _Cell("")
                _roots.operands[-1].append(value_1841)
                value_1842 = _Cell(True)
                _roots.operands[-1].append(value_1842)
                value_1843 = _Cell(True)
                _roots.operands[-1].append(value_1843)
                def value_1844():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1844()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1845 = _roots.keep(value_1844())
                value_1846 = _Cell(value_1845)
                _roots.operands[-1].append(value_1846)
                value_1847 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1838, value_1839, value_1840, value_1841, value_1842, value_1843, value_1846)
                _roots.operands[-1].append(value_1847)
                value_1848 = _Cell(value_1847)
                _roots.operands[-1].append(value_1848)
                value_1849 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1849)
                value_1850 = _Cell(value_1849)
                _roots.operands[-1].append(value_1850)
                with _roots.heap.scope_context:
                    try:
                        value_1851 = "browse-outline"
                        value_1852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1851,))
                        value_1853 = _Cell(value_1852)
                        value_1854 = "medium"
                        value_1855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1854,))
                        value_1856 = _Cell(value_1855)
                        value_1857 = _Vector([value_1853, value_1856], 2)
                        local_t2p_l16664_060f90d63b_1857 = _roots.bind(_Cell(value_1857))
                    finally:
                        _roots.heap.poll()
                    value_1859 = _roots.keep(local_t2p_l16664_060f90d63b_1857)
                    value_1860 = _roots.keep(value_1859)
                value_1861 = _Cell(value_1860)
                _roots.operands[-1].append(value_1861)
                value_1862 = _Cell("productIcon")
                _roots.operands[-1].append(value_1862)
                value_1863 = _Cell(True)
                _roots.operands[-1].append(value_1863)
                value_1864 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1848, value_1850, value_1861, value_1862, value_1863)
                _roots.operands[-1].append(value_1864)
                value_1865 = _Cell(value_1864)
                _roots.operands[-1].append(value_1865)
                value_1866 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1837, value_1865)
            with _roots.heap.statement_context:
                value_1867 = state.global_packages_client_ui_primitives_src_icons__deae8b9c9f.get()
                _roots.operands[-1].append(value_1867)
                value_1868 = _Cell(value_1867)
                _roots.operands[-1].append(value_1868)
                value_1869 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1869)
                value_1870 = _Cell("productIcon")
                _roots.operands[-1].append(value_1870)
                value_1871 = _Cell(2.0)
                _roots.operands[-1].append(value_1871)
                value_1872 = _Cell("")
                _roots.operands[-1].append(value_1872)
                value_1873 = _Cell(True)
                _roots.operands[-1].append(value_1873)
                value_1874 = _Cell(True)
                _roots.operands[-1].append(value_1874)
                def value_1875():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1875()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1876 = _roots.keep(value_1875())
                value_1877 = _Cell(value_1876)
                _roots.operands[-1].append(value_1877)
                value_1878 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1869, value_1870, value_1871, value_1872, value_1873, value_1874, value_1877)
                _roots.operands[-1].append(value_1878)
                value_1879 = _Cell(value_1878)
                _roots.operands[-1].append(value_1879)
                value_1880 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1880)
                value_1881 = _Cell(value_1880)
                _roots.operands[-1].append(value_1881)
                with _roots.heap.scope_context:
                    try:
                        value_1882 = "context-injection-outline"
                        value_1883 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1882,))
                        value_1884 = _Cell(value_1883)
                        value_1885 = "regular"
                        value_1886 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1885,))
                        value_1887 = _Cell(value_1886)
                        value_1888 = _Vector([value_1884, value_1887], 2)
                        local_t2p_l16665_71aa649f35_1888 = _roots.bind(_Cell(value_1888))
                    finally:
                        _roots.heap.poll()
                    value_1890 = _roots.keep(local_t2p_l16665_71aa649f35_1888)
                    value_1891 = _roots.keep(value_1890)
                value_1892 = _Cell(value_1891)
                _roots.operands[-1].append(value_1892)
                value_1893 = _Cell("productIcon")
                _roots.operands[-1].append(value_1893)
                value_1894 = _Cell(True)
                _roots.operands[-1].append(value_1894)
                value_1895 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1879, value_1881, value_1892, value_1893, value_1894)
                _roots.operands[-1].append(value_1895)
                value_1896 = _Cell(value_1895)
                _roots.operands[-1].append(value_1896)
                value_1897 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1868, value_1896)
            with _roots.heap.statement_context:
                value_1898 = state.global_packages_client_ui_primitives_src_icons__efd586454b.get()
                _roots.operands[-1].append(value_1898)
                value_1899 = _Cell(value_1898)
                _roots.operands[-1].append(value_1899)
                value_1900 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1900)
                value_1901 = _Cell("productIcon")
                _roots.operands[-1].append(value_1901)
                value_1902 = _Cell(2.0)
                _roots.operands[-1].append(value_1902)
                value_1903 = _Cell("")
                _roots.operands[-1].append(value_1903)
                value_1904 = _Cell(True)
                _roots.operands[-1].append(value_1904)
                value_1905 = _Cell(True)
                _roots.operands[-1].append(value_1905)
                def value_1906():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1906()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1907 = _roots.keep(value_1906())
                value_1908 = _Cell(value_1907)
                _roots.operands[-1].append(value_1908)
                value_1909 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1900, value_1901, value_1902, value_1903, value_1904, value_1905, value_1908)
                _roots.operands[-1].append(value_1909)
                value_1910 = _Cell(value_1909)
                _roots.operands[-1].append(value_1910)
                value_1911 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1911)
                value_1912 = _Cell(value_1911)
                _roots.operands[-1].append(value_1912)
                with _roots.heap.scope_context:
                    try:
                        value_1913 = "context-injection-outline"
                        value_1914 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1913,))
                        value_1915 = _Cell(value_1914)
                        value_1916 = "medium"
                        value_1917 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1916,))
                        value_1918 = _Cell(value_1917)
                        value_1919 = _Vector([value_1915, value_1918], 2)
                        local_t2p_l16666_643058a0c8_1919 = _roots.bind(_Cell(value_1919))
                    finally:
                        _roots.heap.poll()
                    value_1921 = _roots.keep(local_t2p_l16666_643058a0c8_1919)
                    value_1922 = _roots.keep(value_1921)
                value_1923 = _Cell(value_1922)
                _roots.operands[-1].append(value_1923)
                value_1924 = _Cell("productIcon")
                _roots.operands[-1].append(value_1924)
                value_1925 = _Cell(True)
                _roots.operands[-1].append(value_1925)
                value_1926 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1910, value_1912, value_1923, value_1924, value_1925)
                _roots.operands[-1].append(value_1926)
                value_1927 = _Cell(value_1926)
                _roots.operands[-1].append(value_1927)
                value_1928 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1899, value_1927)
            with _roots.heap.statement_context:
                value_1929 = state.global_packages_client_ui_primitives_src_icons__95a895f0f3.get()
                _roots.operands[-1].append(value_1929)
                value_1930 = _Cell(value_1929)
                _roots.operands[-1].append(value_1930)
                value_1931 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1931)
                value_1932 = _Cell("productIcon")
                _roots.operands[-1].append(value_1932)
                value_1933 = _Cell(2.0)
                _roots.operands[-1].append(value_1933)
                value_1934 = _Cell("")
                _roots.operands[-1].append(value_1934)
                value_1935 = _Cell(True)
                _roots.operands[-1].append(value_1935)
                value_1936 = _Cell(True)
                _roots.operands[-1].append(value_1936)
                def value_1937():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1937()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1938 = _roots.keep(value_1937())
                value_1939 = _Cell(value_1938)
                _roots.operands[-1].append(value_1939)
                value_1940 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1931, value_1932, value_1933, value_1934, value_1935, value_1936, value_1939)
                _roots.operands[-1].append(value_1940)
                value_1941 = _Cell(value_1940)
                _roots.operands[-1].append(value_1941)
                value_1942 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1942)
                value_1943 = _Cell(value_1942)
                _roots.operands[-1].append(value_1943)
                with _roots.heap.scope_context:
                    try:
                        value_1944 = "link-outline"
                        value_1945 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1944,))
                        value_1946 = _Cell(value_1945)
                        value_1947 = "regular"
                        value_1948 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1947,))
                        value_1949 = _Cell(value_1948)
                        value_1950 = _Vector([value_1946, value_1949], 2)
                        local_t2p_l16667_d762f9e5d0_1950 = _roots.bind(_Cell(value_1950))
                    finally:
                        _roots.heap.poll()
                    value_1952 = _roots.keep(local_t2p_l16667_d762f9e5d0_1950)
                    value_1953 = _roots.keep(value_1952)
                value_1954 = _Cell(value_1953)
                _roots.operands[-1].append(value_1954)
                value_1955 = _Cell("productIcon")
                _roots.operands[-1].append(value_1955)
                value_1956 = _Cell(True)
                _roots.operands[-1].append(value_1956)
                value_1957 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1941, value_1943, value_1954, value_1955, value_1956)
                _roots.operands[-1].append(value_1957)
                value_1958 = _Cell(value_1957)
                _roots.operands[-1].append(value_1958)
                value_1959 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1930, value_1958)
            with _roots.heap.statement_context:
                value_1960 = state.global_packages_client_ui_primitives_src_icons__1638491f0d.get()
                _roots.operands[-1].append(value_1960)
                value_1961 = _Cell(value_1960)
                _roots.operands[-1].append(value_1961)
                value_1962 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1962)
                value_1963 = _Cell("productIcon")
                _roots.operands[-1].append(value_1963)
                value_1964 = _Cell(2.0)
                _roots.operands[-1].append(value_1964)
                value_1965 = _Cell("")
                _roots.operands[-1].append(value_1965)
                value_1966 = _Cell(True)
                _roots.operands[-1].append(value_1966)
                value_1967 = _Cell(True)
                _roots.operands[-1].append(value_1967)
                def value_1968():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1968()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_1969 = _roots.keep(value_1968())
                value_1970 = _Cell(value_1969)
                _roots.operands[-1].append(value_1970)
                value_1971 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1962, value_1963, value_1964, value_1965, value_1966, value_1967, value_1970)
                _roots.operands[-1].append(value_1971)
                value_1972 = _Cell(value_1971)
                _roots.operands[-1].append(value_1972)
                value_1973 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_1973)
                value_1974 = _Cell(value_1973)
                _roots.operands[-1].append(value_1974)
                with _roots.heap.scope_context:
                    try:
                        value_1975 = "link-outline"
                        value_1976 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1975,))
                        value_1977 = _Cell(value_1976)
                        value_1978 = "medium"
                        value_1979 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1978,))
                        value_1980 = _Cell(value_1979)
                        value_1981 = _Vector([value_1977, value_1980], 2)
                        local_t2p_l16668_6179528485_1981 = _roots.bind(_Cell(value_1981))
                    finally:
                        _roots.heap.poll()
                    value_1983 = _roots.keep(local_t2p_l16668_6179528485_1981)
                    value_1984 = _roots.keep(value_1983)
                value_1985 = _Cell(value_1984)
                _roots.operands[-1].append(value_1985)
                value_1986 = _Cell("productIcon")
                _roots.operands[-1].append(value_1986)
                value_1987 = _Cell(True)
                _roots.operands[-1].append(value_1987)
                value_1988 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_1972, value_1974, value_1985, value_1986, value_1987)
                _roots.operands[-1].append(value_1988)
                value_1989 = _Cell(value_1988)
                _roots.operands[-1].append(value_1989)
                value_1990 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1961, value_1989)
            with _roots.heap.statement_context:
                value_1991 = state.global_packages_client_ui_primitives_src_icons__cfe3273c79.get()
                _roots.operands[-1].append(value_1991)
                value_1992 = _Cell(value_1991)
                _roots.operands[-1].append(value_1992)
                value_1993 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_1993)
                value_1994 = _Cell("productIcon")
                _roots.operands[-1].append(value_1994)
                value_1995 = _Cell(2.0)
                _roots.operands[-1].append(value_1995)
                value_1996 = _Cell("")
                _roots.operands[-1].append(value_1996)
                value_1997 = _Cell(True)
                _roots.operands[-1].append(value_1997)
                value_1998 = _Cell(True)
                _roots.operands[-1].append(value_1998)
                def value_1999():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1999()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2000 = _roots.keep(value_1999())
                value_2001 = _Cell(value_2000)
                _roots.operands[-1].append(value_2001)
                value_2002 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1993, value_1994, value_1995, value_1996, value_1997, value_1998, value_2001)
                _roots.operands[-1].append(value_2002)
                value_2003 = _Cell(value_2002)
                _roots.operands[-1].append(value_2003)
                value_2004 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2004)
                value_2005 = _Cell(value_2004)
                _roots.operands[-1].append(value_2005)
                with _roots.heap.scope_context:
                    try:
                        value_2006 = "right-up-outline"
                        value_2007 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2006,))
                        value_2008 = _Cell(value_2007)
                        value_2009 = "regular"
                        value_2010 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2009,))
                        value_2011 = _Cell(value_2010)
                        value_2012 = _Vector([value_2008, value_2011], 2)
                        local_t2p_l16669_fce4f8172e_2012 = _roots.bind(_Cell(value_2012))
                    finally:
                        _roots.heap.poll()
                    value_2014 = _roots.keep(local_t2p_l16669_fce4f8172e_2012)
                    value_2015 = _roots.keep(value_2014)
                value_2016 = _Cell(value_2015)
                _roots.operands[-1].append(value_2016)
                value_2017 = _Cell("productIcon")
                _roots.operands[-1].append(value_2017)
                value_2018 = _Cell(True)
                _roots.operands[-1].append(value_2018)
                value_2019 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2003, value_2005, value_2016, value_2017, value_2018)
                _roots.operands[-1].append(value_2019)
                value_2020 = _Cell(value_2019)
                _roots.operands[-1].append(value_2020)
                value_2021 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_1992, value_2020)
            with _roots.heap.statement_context:
                value_2022 = state.global_packages_client_ui_primitives_src_icons__b14d6e91c4.get()
                _roots.operands[-1].append(value_2022)
                value_2023 = _Cell(value_2022)
                _roots.operands[-1].append(value_2023)
                value_2024 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2024)
                value_2025 = _Cell("productIcon")
                _roots.operands[-1].append(value_2025)
                value_2026 = _Cell(2.0)
                _roots.operands[-1].append(value_2026)
                value_2027 = _Cell("")
                _roots.operands[-1].append(value_2027)
                value_2028 = _Cell(True)
                _roots.operands[-1].append(value_2028)
                value_2029 = _Cell(True)
                _roots.operands[-1].append(value_2029)
                def value_2030():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2030()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2031 = _roots.keep(value_2030())
                value_2032 = _Cell(value_2031)
                _roots.operands[-1].append(value_2032)
                value_2033 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2024, value_2025, value_2026, value_2027, value_2028, value_2029, value_2032)
                _roots.operands[-1].append(value_2033)
                value_2034 = _Cell(value_2033)
                _roots.operands[-1].append(value_2034)
                value_2035 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2035)
                value_2036 = _Cell(value_2035)
                _roots.operands[-1].append(value_2036)
                with _roots.heap.scope_context:
                    try:
                        value_2037 = "right-up-outline"
                        value_2038 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2037,))
                        value_2039 = _Cell(value_2038)
                        value_2040 = "medium"
                        value_2041 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2040,))
                        value_2042 = _Cell(value_2041)
                        value_2043 = _Vector([value_2039, value_2042], 2)
                        local_t2p_l16670_39fec412f9_2043 = _roots.bind(_Cell(value_2043))
                    finally:
                        _roots.heap.poll()
                    value_2045 = _roots.keep(local_t2p_l16670_39fec412f9_2043)
                    value_2046 = _roots.keep(value_2045)
                value_2047 = _Cell(value_2046)
                _roots.operands[-1].append(value_2047)
                value_2048 = _Cell("productIcon")
                _roots.operands[-1].append(value_2048)
                value_2049 = _Cell(True)
                _roots.operands[-1].append(value_2049)
                value_2050 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2034, value_2036, value_2047, value_2048, value_2049)
                _roots.operands[-1].append(value_2050)
                value_2051 = _Cell(value_2050)
                _roots.operands[-1].append(value_2051)
                value_2052 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2023, value_2051)
            with _roots.heap.statement_context:
                value_2053 = state.global_packages_client_ui_primitives_src_icons__0e9e1e96b0.get()
                _roots.operands[-1].append(value_2053)
                value_2054 = _Cell(value_2053)
                _roots.operands[-1].append(value_2054)
                value_2055 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2055)
                value_2056 = _Cell("productIcon")
                _roots.operands[-1].append(value_2056)
                value_2057 = _Cell(2.0)
                _roots.operands[-1].append(value_2057)
                value_2058 = _Cell("")
                _roots.operands[-1].append(value_2058)
                value_2059 = _Cell(True)
                _roots.operands[-1].append(value_2059)
                value_2060 = _Cell(True)
                _roots.operands[-1].append(value_2060)
                def value_2061():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2061()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2062 = _roots.keep(value_2061())
                value_2063 = _Cell(value_2062)
                _roots.operands[-1].append(value_2063)
                value_2064 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2055, value_2056, value_2057, value_2058, value_2059, value_2060, value_2063)
                _roots.operands[-1].append(value_2064)
                value_2065 = _Cell(value_2064)
                _roots.operands[-1].append(value_2065)
                value_2066 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2066)
                value_2067 = _Cell(value_2066)
                _roots.operands[-1].append(value_2067)
                with _roots.heap.scope_context:
                    try:
                        value_2068 = "enhance-outline"
                        value_2069 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2068,))
                        value_2070 = _Cell(value_2069)
                        value_2071 = "regular"
                        value_2072 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2071,))
                        value_2073 = _Cell(value_2072)
                        value_2074 = _Vector([value_2070, value_2073], 2)
                        local_t2p_l16671_cd9c33bad5_2074 = _roots.bind(_Cell(value_2074))
                    finally:
                        _roots.heap.poll()
                    value_2076 = _roots.keep(local_t2p_l16671_cd9c33bad5_2074)
                    value_2077 = _roots.keep(value_2076)
                value_2078 = _Cell(value_2077)
                _roots.operands[-1].append(value_2078)
                value_2079 = _Cell("productIcon")
                _roots.operands[-1].append(value_2079)
                value_2080 = _Cell(True)
                _roots.operands[-1].append(value_2080)
                value_2081 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2065, value_2067, value_2078, value_2079, value_2080)
                _roots.operands[-1].append(value_2081)
                value_2082 = _Cell(value_2081)
                _roots.operands[-1].append(value_2082)
                value_2083 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2054, value_2082)
            with _roots.heap.statement_context:
                value_2084 = state.global_packages_client_ui_primitives_src_icons__cf1d547112.get()
                _roots.operands[-1].append(value_2084)
                value_2085 = _Cell(value_2084)
                _roots.operands[-1].append(value_2085)
                value_2086 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2086)
                value_2087 = _Cell("productIcon")
                _roots.operands[-1].append(value_2087)
                value_2088 = _Cell(2.0)
                _roots.operands[-1].append(value_2088)
                value_2089 = _Cell("")
                _roots.operands[-1].append(value_2089)
                value_2090 = _Cell(True)
                _roots.operands[-1].append(value_2090)
                value_2091 = _Cell(True)
                _roots.operands[-1].append(value_2091)
                def value_2092():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2092()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2093 = _roots.keep(value_2092())
                value_2094 = _Cell(value_2093)
                _roots.operands[-1].append(value_2094)
                value_2095 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2086, value_2087, value_2088, value_2089, value_2090, value_2091, value_2094)
                _roots.operands[-1].append(value_2095)
                value_2096 = _Cell(value_2095)
                _roots.operands[-1].append(value_2096)
                value_2097 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2097)
                value_2098 = _Cell(value_2097)
                _roots.operands[-1].append(value_2098)
                with _roots.heap.scope_context:
                    try:
                        value_2099 = "enhance-outline"
                        value_2100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2099,))
                        value_2101 = _Cell(value_2100)
                        value_2102 = "medium"
                        value_2103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2102,))
                        value_2104 = _Cell(value_2103)
                        value_2105 = _Vector([value_2101, value_2104], 2)
                        local_t2p_l16672_0b45ca693e_2105 = _roots.bind(_Cell(value_2105))
                    finally:
                        _roots.heap.poll()
                    value_2107 = _roots.keep(local_t2p_l16672_0b45ca693e_2105)
                    value_2108 = _roots.keep(value_2107)
                value_2109 = _Cell(value_2108)
                _roots.operands[-1].append(value_2109)
                value_2110 = _Cell("productIcon")
                _roots.operands[-1].append(value_2110)
                value_2111 = _Cell(True)
                _roots.operands[-1].append(value_2111)
                value_2112 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2096, value_2098, value_2109, value_2110, value_2111)
                _roots.operands[-1].append(value_2112)
                value_2113 = _Cell(value_2112)
                _roots.operands[-1].append(value_2113)
                value_2114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2085, value_2113)
            with _roots.heap.statement_context:
                value_2115 = state.global_packages_client_ui_primitives_src_icons__4026dc45eb.get()
                _roots.operands[-1].append(value_2115)
                value_2116 = _Cell(value_2115)
                _roots.operands[-1].append(value_2116)
                value_2117 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2117)
                value_2118 = _Cell("productIcon")
                _roots.operands[-1].append(value_2118)
                value_2119 = _Cell(2.0)
                _roots.operands[-1].append(value_2119)
                value_2120 = _Cell("")
                _roots.operands[-1].append(value_2120)
                value_2121 = _Cell(True)
                _roots.operands[-1].append(value_2121)
                value_2122 = _Cell(True)
                _roots.operands[-1].append(value_2122)
                def value_2123():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2123()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2124 = _roots.keep(value_2123())
                value_2125 = _Cell(value_2124)
                _roots.operands[-1].append(value_2125)
                value_2126 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2117, value_2118, value_2119, value_2120, value_2121, value_2122, value_2125)
                _roots.operands[-1].append(value_2126)
                value_2127 = _Cell(value_2126)
                _roots.operands[-1].append(value_2127)
                value_2128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2128)
                value_2129 = _Cell(value_2128)
                _roots.operands[-1].append(value_2129)
                with _roots.heap.scope_context:
                    try:
                        value_2130 = "trash-outline"
                        value_2131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2130,))
                        value_2132 = _Cell(value_2131)
                        value_2133 = "regular"
                        value_2134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2133,))
                        value_2135 = _Cell(value_2134)
                        value_2136 = _Vector([value_2132, value_2135], 2)
                        local_t2p_l16673_cc549361f6_2136 = _roots.bind(_Cell(value_2136))
                    finally:
                        _roots.heap.poll()
                    value_2138 = _roots.keep(local_t2p_l16673_cc549361f6_2136)
                    value_2139 = _roots.keep(value_2138)
                value_2140 = _Cell(value_2139)
                _roots.operands[-1].append(value_2140)
                value_2141 = _Cell("productIcon")
                _roots.operands[-1].append(value_2141)
                value_2142 = _Cell(True)
                _roots.operands[-1].append(value_2142)
                value_2143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2127, value_2129, value_2140, value_2141, value_2142)
                _roots.operands[-1].append(value_2143)
                value_2144 = _Cell(value_2143)
                _roots.operands[-1].append(value_2144)
                value_2145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2116, value_2144)
            with _roots.heap.statement_context:
                value_2146 = state.global_packages_client_ui_primitives_src_icons__a2d10e20f4.get()
                _roots.operands[-1].append(value_2146)
                value_2147 = _Cell(value_2146)
                _roots.operands[-1].append(value_2147)
                value_2148 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2148)
                value_2149 = _Cell("productIcon")
                _roots.operands[-1].append(value_2149)
                value_2150 = _Cell(2.0)
                _roots.operands[-1].append(value_2150)
                value_2151 = _Cell("")
                _roots.operands[-1].append(value_2151)
                value_2152 = _Cell(True)
                _roots.operands[-1].append(value_2152)
                value_2153 = _Cell(True)
                _roots.operands[-1].append(value_2153)
                def value_2154():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2154()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2155 = _roots.keep(value_2154())
                value_2156 = _Cell(value_2155)
                _roots.operands[-1].append(value_2156)
                value_2157 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2148, value_2149, value_2150, value_2151, value_2152, value_2153, value_2156)
                _roots.operands[-1].append(value_2157)
                value_2158 = _Cell(value_2157)
                _roots.operands[-1].append(value_2158)
                value_2159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2159)
                value_2160 = _Cell(value_2159)
                _roots.operands[-1].append(value_2160)
                with _roots.heap.scope_context:
                    try:
                        value_2161 = "trash-outline"
                        value_2162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2161,))
                        value_2163 = _Cell(value_2162)
                        value_2164 = "medium"
                        value_2165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2164,))
                        value_2166 = _Cell(value_2165)
                        value_2167 = _Vector([value_2163, value_2166], 2)
                        local_t2p_l16674_154d1a93c0_2167 = _roots.bind(_Cell(value_2167))
                    finally:
                        _roots.heap.poll()
                    value_2169 = _roots.keep(local_t2p_l16674_154d1a93c0_2167)
                    value_2170 = _roots.keep(value_2169)
                value_2171 = _Cell(value_2170)
                _roots.operands[-1].append(value_2171)
                value_2172 = _Cell("productIcon")
                _roots.operands[-1].append(value_2172)
                value_2173 = _Cell(True)
                _roots.operands[-1].append(value_2173)
                value_2174 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2158, value_2160, value_2171, value_2172, value_2173)
                _roots.operands[-1].append(value_2174)
                value_2175 = _Cell(value_2174)
                _roots.operands[-1].append(value_2175)
                value_2176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2147, value_2175)
            with _roots.heap.statement_context:
                value_2177 = state.global_packages_client_ui_primitives_src_icons__e30e75eb77.get()
                _roots.operands[-1].append(value_2177)
                value_2178 = _Cell(value_2177)
                _roots.operands[-1].append(value_2178)
                value_2179 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2179)
                value_2180 = _Cell("productIcon")
                _roots.operands[-1].append(value_2180)
                value_2181 = _Cell(2.0)
                _roots.operands[-1].append(value_2181)
                value_2182 = _Cell("")
                _roots.operands[-1].append(value_2182)
                value_2183 = _Cell(True)
                _roots.operands[-1].append(value_2183)
                value_2184 = _Cell(True)
                _roots.operands[-1].append(value_2184)
                def value_2185():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2185()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2186 = _roots.keep(value_2185())
                value_2187 = _Cell(value_2186)
                _roots.operands[-1].append(value_2187)
                value_2188 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2179, value_2180, value_2181, value_2182, value_2183, value_2184, value_2187)
                _roots.operands[-1].append(value_2188)
                value_2189 = _Cell(value_2188)
                _roots.operands[-1].append(value_2189)
                value_2190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2190)
                value_2191 = _Cell(value_2190)
                _roots.operands[-1].append(value_2191)
                with _roots.heap.scope_context:
                    try:
                        value_2192 = "warning-outline"
                        value_2193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2192,))
                        value_2194 = _Cell(value_2193)
                        value_2195 = "regular"
                        value_2196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2195,))
                        value_2197 = _Cell(value_2196)
                        value_2198 = _Vector([value_2194, value_2197], 2)
                        local_t2p_l16675_d82142fe33_2198 = _roots.bind(_Cell(value_2198))
                    finally:
                        _roots.heap.poll()
                    value_2200 = _roots.keep(local_t2p_l16675_d82142fe33_2198)
                    value_2201 = _roots.keep(value_2200)
                value_2202 = _Cell(value_2201)
                _roots.operands[-1].append(value_2202)
                value_2203 = _Cell("productIcon")
                _roots.operands[-1].append(value_2203)
                value_2204 = _Cell(True)
                _roots.operands[-1].append(value_2204)
                value_2205 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2189, value_2191, value_2202, value_2203, value_2204)
                _roots.operands[-1].append(value_2205)
                value_2206 = _Cell(value_2205)
                _roots.operands[-1].append(value_2206)
                value_2207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2178, value_2206)
            with _roots.heap.statement_context:
                value_2208 = state.global_packages_client_ui_primitives_src_icons__c6bbc5ff80.get()
                _roots.operands[-1].append(value_2208)
                value_2209 = _Cell(value_2208)
                _roots.operands[-1].append(value_2209)
                value_2210 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2210)
                value_2211 = _Cell("productIcon")
                _roots.operands[-1].append(value_2211)
                value_2212 = _Cell(2.0)
                _roots.operands[-1].append(value_2212)
                value_2213 = _Cell("")
                _roots.operands[-1].append(value_2213)
                value_2214 = _Cell(True)
                _roots.operands[-1].append(value_2214)
                value_2215 = _Cell(True)
                _roots.operands[-1].append(value_2215)
                def value_2216():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2216()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2217 = _roots.keep(value_2216())
                value_2218 = _Cell(value_2217)
                _roots.operands[-1].append(value_2218)
                value_2219 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2210, value_2211, value_2212, value_2213, value_2214, value_2215, value_2218)
                _roots.operands[-1].append(value_2219)
                value_2220 = _Cell(value_2219)
                _roots.operands[-1].append(value_2220)
                value_2221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2221)
                value_2222 = _Cell(value_2221)
                _roots.operands[-1].append(value_2222)
                with _roots.heap.scope_context:
                    try:
                        value_2223 = "warning-outline"
                        value_2224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2223,))
                        value_2225 = _Cell(value_2224)
                        value_2226 = "medium"
                        value_2227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2226,))
                        value_2228 = _Cell(value_2227)
                        value_2229 = _Vector([value_2225, value_2228], 2)
                        local_t2p_l16676_b6de6263e1_2229 = _roots.bind(_Cell(value_2229))
                    finally:
                        _roots.heap.poll()
                    value_2231 = _roots.keep(local_t2p_l16676_b6de6263e1_2229)
                    value_2232 = _roots.keep(value_2231)
                value_2233 = _Cell(value_2232)
                _roots.operands[-1].append(value_2233)
                value_2234 = _Cell("productIcon")
                _roots.operands[-1].append(value_2234)
                value_2235 = _Cell(True)
                _roots.operands[-1].append(value_2235)
                value_2236 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2220, value_2222, value_2233, value_2234, value_2235)
                _roots.operands[-1].append(value_2236)
                value_2237 = _Cell(value_2236)
                _roots.operands[-1].append(value_2237)
                value_2238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2209, value_2237)
            with _roots.heap.statement_context:
                value_2239 = state.global_packages_client_ui_primitives_src_icons__4c3e66582e.get()
                _roots.operands[-1].append(value_2239)
                value_2240 = _Cell(value_2239)
                _roots.operands[-1].append(value_2240)
                value_2241 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2241)
                value_2242 = _Cell("productIcon")
                _roots.operands[-1].append(value_2242)
                value_2243 = _Cell(2.0)
                _roots.operands[-1].append(value_2243)
                value_2244 = _Cell("")
                _roots.operands[-1].append(value_2244)
                value_2245 = _Cell(True)
                _roots.operands[-1].append(value_2245)
                value_2246 = _Cell(True)
                _roots.operands[-1].append(value_2246)
                def value_2247():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2247()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2248 = _roots.keep(value_2247())
                value_2249 = _Cell(value_2248)
                _roots.operands[-1].append(value_2249)
                value_2250 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2241, value_2242, value_2243, value_2244, value_2245, value_2246, value_2249)
                _roots.operands[-1].append(value_2250)
                value_2251 = _Cell(value_2250)
                _roots.operands[-1].append(value_2251)
                value_2252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2252)
                value_2253 = _Cell(value_2252)
                _roots.operands[-1].append(value_2253)
                with _roots.heap.scope_context:
                    try:
                        value_2254 = "check-circle-fill"
                        value_2255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2254,))
                        value_2256 = _Cell(value_2255)
                        value_2257 = "regular"
                        value_2258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2257,))
                        value_2259 = _Cell(value_2258)
                        value_2260 = _Vector([value_2256, value_2259], 2)
                        local_t2p_l16677_36428b116d_2260 = _roots.bind(_Cell(value_2260))
                    finally:
                        _roots.heap.poll()
                    value_2262 = _roots.keep(local_t2p_l16677_36428b116d_2260)
                    value_2263 = _roots.keep(value_2262)
                value_2264 = _Cell(value_2263)
                _roots.operands[-1].append(value_2264)
                value_2265 = _Cell("productIcon")
                _roots.operands[-1].append(value_2265)
                value_2266 = _Cell(True)
                _roots.operands[-1].append(value_2266)
                value_2267 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2251, value_2253, value_2264, value_2265, value_2266)
                _roots.operands[-1].append(value_2267)
                value_2268 = _Cell(value_2267)
                _roots.operands[-1].append(value_2268)
                value_2269 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2240, value_2268)
            with _roots.heap.statement_context:
                value_2270 = state.global_packages_client_ui_primitives_src_icons__38d27e92f7.get()
                _roots.operands[-1].append(value_2270)
                value_2271 = _Cell(value_2270)
                _roots.operands[-1].append(value_2271)
                value_2272 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2272)
                value_2273 = _Cell("productIcon")
                _roots.operands[-1].append(value_2273)
                value_2274 = _Cell(2.0)
                _roots.operands[-1].append(value_2274)
                value_2275 = _Cell("")
                _roots.operands[-1].append(value_2275)
                value_2276 = _Cell(True)
                _roots.operands[-1].append(value_2276)
                value_2277 = _Cell(True)
                _roots.operands[-1].append(value_2277)
                def value_2278():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2278()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2279 = _roots.keep(value_2278())
                value_2280 = _Cell(value_2279)
                _roots.operands[-1].append(value_2280)
                value_2281 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2272, value_2273, value_2274, value_2275, value_2276, value_2277, value_2280)
                _roots.operands[-1].append(value_2281)
                value_2282 = _Cell(value_2281)
                _roots.operands[-1].append(value_2282)
                value_2283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2283)
                value_2284 = _Cell(value_2283)
                _roots.operands[-1].append(value_2284)
                with _roots.heap.scope_context:
                    try:
                        value_2285 = "check-circle-fill"
                        value_2286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2285,))
                        value_2287 = _Cell(value_2286)
                        value_2288 = "medium"
                        value_2289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2288,))
                        value_2290 = _Cell(value_2289)
                        value_2291 = _Vector([value_2287, value_2290], 2)
                        local_t2p_l16678_5cd930e7cd_2291 = _roots.bind(_Cell(value_2291))
                    finally:
                        _roots.heap.poll()
                    value_2293 = _roots.keep(local_t2p_l16678_5cd930e7cd_2291)
                    value_2294 = _roots.keep(value_2293)
                value_2295 = _Cell(value_2294)
                _roots.operands[-1].append(value_2295)
                value_2296 = _Cell("productIcon")
                _roots.operands[-1].append(value_2296)
                value_2297 = _Cell(True)
                _roots.operands[-1].append(value_2297)
                value_2298 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2282, value_2284, value_2295, value_2296, value_2297)
                _roots.operands[-1].append(value_2298)
                value_2299 = _Cell(value_2298)
                _roots.operands[-1].append(value_2299)
                value_2300 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2271, value_2299)
            with _roots.heap.statement_context:
                value_2301 = state.global_packages_client_ui_primitives_src_icons__1945759d7a.get()
                _roots.operands[-1].append(value_2301)
                value_2302 = _Cell(value_2301)
                _roots.operands[-1].append(value_2302)
                value_2303 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2303)
                value_2304 = _Cell("productIcon")
                _roots.operands[-1].append(value_2304)
                value_2305 = _Cell(2.0)
                _roots.operands[-1].append(value_2305)
                value_2306 = _Cell("")
                _roots.operands[-1].append(value_2306)
                value_2307 = _Cell(True)
                _roots.operands[-1].append(value_2307)
                value_2308 = _Cell(True)
                _roots.operands[-1].append(value_2308)
                def value_2309():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2309()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2310 = _roots.keep(value_2309())
                value_2311 = _Cell(value_2310)
                _roots.operands[-1].append(value_2311)
                value_2312 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2303, value_2304, value_2305, value_2306, value_2307, value_2308, value_2311)
                _roots.operands[-1].append(value_2312)
                value_2313 = _Cell(value_2312)
                _roots.operands[-1].append(value_2313)
                value_2314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2314)
                value_2315 = _Cell(value_2314)
                _roots.operands[-1].append(value_2315)
                with _roots.heap.scope_context:
                    try:
                        value_2316 = "warning-triangle-outline"
                        value_2317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2316,))
                        value_2318 = _Cell(value_2317)
                        value_2319 = "regular"
                        value_2320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2319,))
                        value_2321 = _Cell(value_2320)
                        value_2322 = _Vector([value_2318, value_2321], 2)
                        local_t2p_l16679_37183971ed_2322 = _roots.bind(_Cell(value_2322))
                    finally:
                        _roots.heap.poll()
                    value_2324 = _roots.keep(local_t2p_l16679_37183971ed_2322)
                    value_2325 = _roots.keep(value_2324)
                value_2326 = _Cell(value_2325)
                _roots.operands[-1].append(value_2326)
                value_2327 = _Cell("productIcon")
                _roots.operands[-1].append(value_2327)
                value_2328 = _Cell(True)
                _roots.operands[-1].append(value_2328)
                value_2329 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2313, value_2315, value_2326, value_2327, value_2328)
                _roots.operands[-1].append(value_2329)
                value_2330 = _Cell(value_2329)
                _roots.operands[-1].append(value_2330)
                value_2331 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2302, value_2330)
            with _roots.heap.statement_context:
                value_2332 = state.global_packages_client_ui_primitives_src_icons__12e58151e6.get()
                _roots.operands[-1].append(value_2332)
                value_2333 = _Cell(value_2332)
                _roots.operands[-1].append(value_2333)
                value_2334 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2334)
                value_2335 = _Cell("productIcon")
                _roots.operands[-1].append(value_2335)
                value_2336 = _Cell(2.0)
                _roots.operands[-1].append(value_2336)
                value_2337 = _Cell("")
                _roots.operands[-1].append(value_2337)
                value_2338 = _Cell(True)
                _roots.operands[-1].append(value_2338)
                value_2339 = _Cell(True)
                _roots.operands[-1].append(value_2339)
                def value_2340():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2340()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2341 = _roots.keep(value_2340())
                value_2342 = _Cell(value_2341)
                _roots.operands[-1].append(value_2342)
                value_2343 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2334, value_2335, value_2336, value_2337, value_2338, value_2339, value_2342)
                _roots.operands[-1].append(value_2343)
                value_2344 = _Cell(value_2343)
                _roots.operands[-1].append(value_2344)
                value_2345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2345)
                value_2346 = _Cell(value_2345)
                _roots.operands[-1].append(value_2346)
                with _roots.heap.scope_context:
                    try:
                        value_2347 = "warning-triangle-outline"
                        value_2348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2347,))
                        value_2349 = _Cell(value_2348)
                        value_2350 = "medium"
                        value_2351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2350,))
                        value_2352 = _Cell(value_2351)
                        value_2353 = _Vector([value_2349, value_2352], 2)
                        local_t2p_l16680_8c2566aef7_2353 = _roots.bind(_Cell(value_2353))
                    finally:
                        _roots.heap.poll()
                    value_2355 = _roots.keep(local_t2p_l16680_8c2566aef7_2353)
                    value_2356 = _roots.keep(value_2355)
                value_2357 = _Cell(value_2356)
                _roots.operands[-1].append(value_2357)
                value_2358 = _Cell("productIcon")
                _roots.operands[-1].append(value_2358)
                value_2359 = _Cell(True)
                _roots.operands[-1].append(value_2359)
                value_2360 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2344, value_2346, value_2357, value_2358, value_2359)
                _roots.operands[-1].append(value_2360)
                value_2361 = _Cell(value_2360)
                _roots.operands[-1].append(value_2361)
                value_2362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2333, value_2361)
            with _roots.heap.statement_context:
                value_2363 = state.global_packages_client_ui_primitives_src_icons__bd51bbdb05.get()
                _roots.operands[-1].append(value_2363)
                value_2364 = _Cell(value_2363)
                _roots.operands[-1].append(value_2364)
                value_2365 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2365)
                value_2366 = _Cell("productIcon")
                _roots.operands[-1].append(value_2366)
                value_2367 = _Cell(2.0)
                _roots.operands[-1].append(value_2367)
                value_2368 = _Cell("")
                _roots.operands[-1].append(value_2368)
                value_2369 = _Cell(True)
                _roots.operands[-1].append(value_2369)
                value_2370 = _Cell(True)
                _roots.operands[-1].append(value_2370)
                def value_2371():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2371()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2372 = _roots.keep(value_2371())
                value_2373 = _Cell(value_2372)
                _roots.operands[-1].append(value_2373)
                value_2374 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2365, value_2366, value_2367, value_2368, value_2369, value_2370, value_2373)
                _roots.operands[-1].append(value_2374)
                value_2375 = _Cell(value_2374)
                _roots.operands[-1].append(value_2375)
                value_2376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2376)
                value_2377 = _Cell(value_2376)
                _roots.operands[-1].append(value_2377)
                with _roots.heap.scope_context:
                    try:
                        value_2378 = "user-outline"
                        value_2379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2378,))
                        value_2380 = _Cell(value_2379)
                        value_2381 = "regular"
                        value_2382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2381,))
                        value_2383 = _Cell(value_2382)
                        value_2384 = _Vector([value_2380, value_2383], 2)
                        local_t2p_l16681_5c4b709130_2384 = _roots.bind(_Cell(value_2384))
                    finally:
                        _roots.heap.poll()
                    value_2386 = _roots.keep(local_t2p_l16681_5c4b709130_2384)
                    value_2387 = _roots.keep(value_2386)
                value_2388 = _Cell(value_2387)
                _roots.operands[-1].append(value_2388)
                value_2389 = _Cell("productIcon")
                _roots.operands[-1].append(value_2389)
                value_2390 = _Cell(True)
                _roots.operands[-1].append(value_2390)
                value_2391 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2375, value_2377, value_2388, value_2389, value_2390)
                _roots.operands[-1].append(value_2391)
                value_2392 = _Cell(value_2391)
                _roots.operands[-1].append(value_2392)
                value_2393 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2364, value_2392)
            with _roots.heap.statement_context:
                value_2394 = state.global_packages_client_ui_primitives_src_icons__8e03c8c77d.get()
                _roots.operands[-1].append(value_2394)
                value_2395 = _Cell(value_2394)
                _roots.operands[-1].append(value_2395)
                value_2396 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2396)
                value_2397 = _Cell("productIcon")
                _roots.operands[-1].append(value_2397)
                value_2398 = _Cell(2.0)
                _roots.operands[-1].append(value_2398)
                value_2399 = _Cell("")
                _roots.operands[-1].append(value_2399)
                value_2400 = _Cell(True)
                _roots.operands[-1].append(value_2400)
                value_2401 = _Cell(True)
                _roots.operands[-1].append(value_2401)
                def value_2402():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2402()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2403 = _roots.keep(value_2402())
                value_2404 = _Cell(value_2403)
                _roots.operands[-1].append(value_2404)
                value_2405 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2396, value_2397, value_2398, value_2399, value_2400, value_2401, value_2404)
                _roots.operands[-1].append(value_2405)
                value_2406 = _Cell(value_2405)
                _roots.operands[-1].append(value_2406)
                value_2407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2407)
                value_2408 = _Cell(value_2407)
                _roots.operands[-1].append(value_2408)
                with _roots.heap.scope_context:
                    try:
                        value_2409 = "user-outline"
                        value_2410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2409,))
                        value_2411 = _Cell(value_2410)
                        value_2412 = "medium"
                        value_2413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2412,))
                        value_2414 = _Cell(value_2413)
                        value_2415 = _Vector([value_2411, value_2414], 2)
                        local_t2p_l16682_6e40f6f378_2415 = _roots.bind(_Cell(value_2415))
                    finally:
                        _roots.heap.poll()
                    value_2417 = _roots.keep(local_t2p_l16682_6e40f6f378_2415)
                    value_2418 = _roots.keep(value_2417)
                value_2419 = _Cell(value_2418)
                _roots.operands[-1].append(value_2419)
                value_2420 = _Cell("productIcon")
                _roots.operands[-1].append(value_2420)
                value_2421 = _Cell(True)
                _roots.operands[-1].append(value_2421)
                value_2422 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2406, value_2408, value_2419, value_2420, value_2421)
                _roots.operands[-1].append(value_2422)
                value_2423 = _Cell(value_2422)
                _roots.operands[-1].append(value_2423)
                value_2424 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2395, value_2423)
            with _roots.heap.statement_context:
                value_2425 = state.global_packages_client_ui_primitives_src_icons__185fb77996.get()
                _roots.operands[-1].append(value_2425)
                value_2426 = _Cell(value_2425)
                _roots.operands[-1].append(value_2426)
                value_2427 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2427)
                value_2428 = _Cell("productIcon")
                _roots.operands[-1].append(value_2428)
                value_2429 = _Cell(2.0)
                _roots.operands[-1].append(value_2429)
                value_2430 = _Cell("")
                _roots.operands[-1].append(value_2430)
                value_2431 = _Cell(True)
                _roots.operands[-1].append(value_2431)
                value_2432 = _Cell(True)
                _roots.operands[-1].append(value_2432)
                def value_2433():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2433()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2434 = _roots.keep(value_2433())
                value_2435 = _Cell(value_2434)
                _roots.operands[-1].append(value_2435)
                value_2436 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2427, value_2428, value_2429, value_2430, value_2431, value_2432, value_2435)
                _roots.operands[-1].append(value_2436)
                value_2437 = _Cell(value_2436)
                _roots.operands[-1].append(value_2437)
                value_2438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2438)
                value_2439 = _Cell(value_2438)
                _roots.operands[-1].append(value_2439)
                with _roots.heap.scope_context:
                    try:
                        value_2440 = "users-outline"
                        value_2441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2440,))
                        value_2442 = _Cell(value_2441)
                        value_2443 = "regular"
                        value_2444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2443,))
                        value_2445 = _Cell(value_2444)
                        value_2446 = _Vector([value_2442, value_2445], 2)
                        local_t2p_l16683_cd268821ec_2446 = _roots.bind(_Cell(value_2446))
                    finally:
                        _roots.heap.poll()
                    value_2448 = _roots.keep(local_t2p_l16683_cd268821ec_2446)
                    value_2449 = _roots.keep(value_2448)
                value_2450 = _Cell(value_2449)
                _roots.operands[-1].append(value_2450)
                value_2451 = _Cell("productIcon")
                _roots.operands[-1].append(value_2451)
                value_2452 = _Cell(True)
                _roots.operands[-1].append(value_2452)
                value_2453 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2437, value_2439, value_2450, value_2451, value_2452)
                _roots.operands[-1].append(value_2453)
                value_2454 = _Cell(value_2453)
                _roots.operands[-1].append(value_2454)
                value_2455 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2426, value_2454)
            with _roots.heap.statement_context:
                value_2456 = state.global_packages_client_ui_primitives_src_icons__8fcc292f66.get()
                _roots.operands[-1].append(value_2456)
                value_2457 = _Cell(value_2456)
                _roots.operands[-1].append(value_2457)
                value_2458 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2458)
                value_2459 = _Cell("productIcon")
                _roots.operands[-1].append(value_2459)
                value_2460 = _Cell(2.0)
                _roots.operands[-1].append(value_2460)
                value_2461 = _Cell("")
                _roots.operands[-1].append(value_2461)
                value_2462 = _Cell(True)
                _roots.operands[-1].append(value_2462)
                value_2463 = _Cell(True)
                _roots.operands[-1].append(value_2463)
                def value_2464():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2464()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2465 = _roots.keep(value_2464())
                value_2466 = _Cell(value_2465)
                _roots.operands[-1].append(value_2466)
                value_2467 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2458, value_2459, value_2460, value_2461, value_2462, value_2463, value_2466)
                _roots.operands[-1].append(value_2467)
                value_2468 = _Cell(value_2467)
                _roots.operands[-1].append(value_2468)
                value_2469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2469)
                value_2470 = _Cell(value_2469)
                _roots.operands[-1].append(value_2470)
                with _roots.heap.scope_context:
                    try:
                        value_2471 = "users-outline"
                        value_2472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2471,))
                        value_2473 = _Cell(value_2472)
                        value_2474 = "medium"
                        value_2475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2474,))
                        value_2476 = _Cell(value_2475)
                        value_2477 = _Vector([value_2473, value_2476], 2)
                        local_t2p_l16684_f14268ef84_2477 = _roots.bind(_Cell(value_2477))
                    finally:
                        _roots.heap.poll()
                    value_2479 = _roots.keep(local_t2p_l16684_f14268ef84_2477)
                    value_2480 = _roots.keep(value_2479)
                value_2481 = _Cell(value_2480)
                _roots.operands[-1].append(value_2481)
                value_2482 = _Cell("productIcon")
                _roots.operands[-1].append(value_2482)
                value_2483 = _Cell(True)
                _roots.operands[-1].append(value_2483)
                value_2484 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2468, value_2470, value_2481, value_2482, value_2483)
                _roots.operands[-1].append(value_2484)
                value_2485 = _Cell(value_2484)
                _roots.operands[-1].append(value_2485)
                value_2486 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2457, value_2485)
            with _roots.heap.statement_context:
                value_2487 = state.global_packages_client_ui_primitives_src_icons__172837f714.get()
                _roots.operands[-1].append(value_2487)
                value_2488 = _Cell(value_2487)
                _roots.operands[-1].append(value_2488)
                value_2489 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2489)
                value_2490 = _Cell("productIcon")
                _roots.operands[-1].append(value_2490)
                value_2491 = _Cell(2.0)
                _roots.operands[-1].append(value_2491)
                value_2492 = _Cell("")
                _roots.operands[-1].append(value_2492)
                value_2493 = _Cell(True)
                _roots.operands[-1].append(value_2493)
                value_2494 = _Cell(True)
                _roots.operands[-1].append(value_2494)
                def value_2495():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2495()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2496 = _roots.keep(value_2495())
                value_2497 = _Cell(value_2496)
                _roots.operands[-1].append(value_2497)
                value_2498 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2489, value_2490, value_2491, value_2492, value_2493, value_2494, value_2497)
                _roots.operands[-1].append(value_2498)
                value_2499 = _Cell(value_2498)
                _roots.operands[-1].append(value_2499)
                value_2500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2500)
                value_2501 = _Cell(value_2500)
                _roots.operands[-1].append(value_2501)
                with _roots.heap.scope_context:
                    try:
                        value_2502 = "paper-plane-outline"
                        value_2503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2502,))
                        value_2504 = _Cell(value_2503)
                        value_2505 = "regular"
                        value_2506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2505,))
                        value_2507 = _Cell(value_2506)
                        value_2508 = _Vector([value_2504, value_2507], 2)
                        local_t2p_l16685_5e403884e4_2508 = _roots.bind(_Cell(value_2508))
                    finally:
                        _roots.heap.poll()
                    value_2510 = _roots.keep(local_t2p_l16685_5e403884e4_2508)
                    value_2511 = _roots.keep(value_2510)
                value_2512 = _Cell(value_2511)
                _roots.operands[-1].append(value_2512)
                value_2513 = _Cell("productIcon")
                _roots.operands[-1].append(value_2513)
                value_2514 = _Cell(True)
                _roots.operands[-1].append(value_2514)
                value_2515 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2499, value_2501, value_2512, value_2513, value_2514)
                _roots.operands[-1].append(value_2515)
                value_2516 = _Cell(value_2515)
                _roots.operands[-1].append(value_2516)
                value_2517 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2488, value_2516)
            with _roots.heap.statement_context:
                value_2518 = state.global_packages_client_ui_primitives_src_icons__ea9faeaa55.get()
                _roots.operands[-1].append(value_2518)
                value_2519 = _Cell(value_2518)
                _roots.operands[-1].append(value_2519)
                value_2520 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2520)
                value_2521 = _Cell("productIcon")
                _roots.operands[-1].append(value_2521)
                value_2522 = _Cell(2.0)
                _roots.operands[-1].append(value_2522)
                value_2523 = _Cell("")
                _roots.operands[-1].append(value_2523)
                value_2524 = _Cell(True)
                _roots.operands[-1].append(value_2524)
                value_2525 = _Cell(True)
                _roots.operands[-1].append(value_2525)
                def value_2526():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2526()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2527 = _roots.keep(value_2526())
                value_2528 = _Cell(value_2527)
                _roots.operands[-1].append(value_2528)
                value_2529 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2520, value_2521, value_2522, value_2523, value_2524, value_2525, value_2528)
                _roots.operands[-1].append(value_2529)
                value_2530 = _Cell(value_2529)
                _roots.operands[-1].append(value_2530)
                value_2531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2531)
                value_2532 = _Cell(value_2531)
                _roots.operands[-1].append(value_2532)
                with _roots.heap.scope_context:
                    try:
                        value_2533 = "paper-plane-outline"
                        value_2534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2533,))
                        value_2535 = _Cell(value_2534)
                        value_2536 = "medium"
                        value_2537 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2536,))
                        value_2538 = _Cell(value_2537)
                        value_2539 = _Vector([value_2535, value_2538], 2)
                        local_t2p_l16686_23e0bcf0d7_2539 = _roots.bind(_Cell(value_2539))
                    finally:
                        _roots.heap.poll()
                    value_2541 = _roots.keep(local_t2p_l16686_23e0bcf0d7_2539)
                    value_2542 = _roots.keep(value_2541)
                value_2543 = _Cell(value_2542)
                _roots.operands[-1].append(value_2543)
                value_2544 = _Cell("productIcon")
                _roots.operands[-1].append(value_2544)
                value_2545 = _Cell(True)
                _roots.operands[-1].append(value_2545)
                value_2546 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2530, value_2532, value_2543, value_2544, value_2545)
                _roots.operands[-1].append(value_2546)
                value_2547 = _Cell(value_2546)
                _roots.operands[-1].append(value_2547)
                value_2548 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2519, value_2547)
            with _roots.heap.statement_context:
                value_2549 = state.global_packages_client_ui_primitives_src_icons__377fc6d84f.get()
                _roots.operands[-1].append(value_2549)
                value_2550 = _Cell(value_2549)
                _roots.operands[-1].append(value_2550)
                value_2551 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2551)
                value_2552 = _Cell("productIcon")
                _roots.operands[-1].append(value_2552)
                value_2553 = _Cell(2.0)
                _roots.operands[-1].append(value_2553)
                value_2554 = _Cell("")
                _roots.operands[-1].append(value_2554)
                value_2555 = _Cell(True)
                _roots.operands[-1].append(value_2555)
                value_2556 = _Cell(True)
                _roots.operands[-1].append(value_2556)
                def value_2557():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2557()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2558 = _roots.keep(value_2557())
                value_2559 = _Cell(value_2558)
                _roots.operands[-1].append(value_2559)
                value_2560 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2551, value_2552, value_2553, value_2554, value_2555, value_2556, value_2559)
                _roots.operands[-1].append(value_2560)
                value_2561 = _Cell(value_2560)
                _roots.operands[-1].append(value_2561)
                value_2562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2562)
                value_2563 = _Cell(value_2562)
                _roots.operands[-1].append(value_2563)
                with _roots.heap.scope_context:
                    try:
                        value_2564 = "stop-fill"
                        value_2565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2564,))
                        value_2566 = _Cell(value_2565)
                        value_2567 = "regular"
                        value_2568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2567,))
                        value_2569 = _Cell(value_2568)
                        value_2570 = _Vector([value_2566, value_2569], 2)
                        local_t2p_l16687_53f8f50bc6_2570 = _roots.bind(_Cell(value_2570))
                    finally:
                        _roots.heap.poll()
                    value_2572 = _roots.keep(local_t2p_l16687_53f8f50bc6_2570)
                    value_2573 = _roots.keep(value_2572)
                value_2574 = _Cell(value_2573)
                _roots.operands[-1].append(value_2574)
                value_2575 = _Cell("productIcon")
                _roots.operands[-1].append(value_2575)
                value_2576 = _Cell(True)
                _roots.operands[-1].append(value_2576)
                value_2577 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2561, value_2563, value_2574, value_2575, value_2576)
                _roots.operands[-1].append(value_2577)
                value_2578 = _Cell(value_2577)
                _roots.operands[-1].append(value_2578)
                value_2579 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2550, value_2578)
            with _roots.heap.statement_context:
                value_2580 = state.global_packages_client_ui_primitives_src_icons__a2860d4513.get()
                _roots.operands[-1].append(value_2580)
                value_2581 = _Cell(value_2580)
                _roots.operands[-1].append(value_2581)
                value_2582 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2582)
                value_2583 = _Cell("productIcon")
                _roots.operands[-1].append(value_2583)
                value_2584 = _Cell(2.0)
                _roots.operands[-1].append(value_2584)
                value_2585 = _Cell("")
                _roots.operands[-1].append(value_2585)
                value_2586 = _Cell(True)
                _roots.operands[-1].append(value_2586)
                value_2587 = _Cell(True)
                _roots.operands[-1].append(value_2587)
                def value_2588():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2588()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2589 = _roots.keep(value_2588())
                value_2590 = _Cell(value_2589)
                _roots.operands[-1].append(value_2590)
                value_2591 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2582, value_2583, value_2584, value_2585, value_2586, value_2587, value_2590)
                _roots.operands[-1].append(value_2591)
                value_2592 = _Cell(value_2591)
                _roots.operands[-1].append(value_2592)
                value_2593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2593)
                value_2594 = _Cell(value_2593)
                _roots.operands[-1].append(value_2594)
                with _roots.heap.scope_context:
                    try:
                        value_2595 = "stop-fill"
                        value_2596 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2595,))
                        value_2597 = _Cell(value_2596)
                        value_2598 = "medium"
                        value_2599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2598,))
                        value_2600 = _Cell(value_2599)
                        value_2601 = _Vector([value_2597, value_2600], 2)
                        local_t2p_l16688_474a65fa81_2601 = _roots.bind(_Cell(value_2601))
                    finally:
                        _roots.heap.poll()
                    value_2603 = _roots.keep(local_t2p_l16688_474a65fa81_2601)
                    value_2604 = _roots.keep(value_2603)
                value_2605 = _Cell(value_2604)
                _roots.operands[-1].append(value_2605)
                value_2606 = _Cell("productIcon")
                _roots.operands[-1].append(value_2606)
                value_2607 = _Cell(True)
                _roots.operands[-1].append(value_2607)
                value_2608 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2592, value_2594, value_2605, value_2606, value_2607)
                _roots.operands[-1].append(value_2608)
                value_2609 = _Cell(value_2608)
                _roots.operands[-1].append(value_2609)
                value_2610 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2581, value_2609)
            with _roots.heap.statement_context:
                value_2611 = state.global_packages_client_ui_primitives_src_icons__69b1c580b2.get()
                _roots.operands[-1].append(value_2611)
                value_2612 = _Cell(value_2611)
                _roots.operands[-1].append(value_2612)
                value_2613 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2613)
                value_2614 = _Cell("productIcon")
                _roots.operands[-1].append(value_2614)
                value_2615 = _Cell(2.0)
                _roots.operands[-1].append(value_2615)
                value_2616 = _Cell("")
                _roots.operands[-1].append(value_2616)
                value_2617 = _Cell(True)
                _roots.operands[-1].append(value_2617)
                value_2618 = _Cell(True)
                _roots.operands[-1].append(value_2618)
                def value_2619():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2619()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2620 = _roots.keep(value_2619())
                value_2621 = _Cell(value_2620)
                _roots.operands[-1].append(value_2621)
                value_2622 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2613, value_2614, value_2615, value_2616, value_2617, value_2618, value_2621)
                _roots.operands[-1].append(value_2622)
                value_2623 = _Cell(value_2622)
                _roots.operands[-1].append(value_2623)
                value_2624 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2624)
                value_2625 = _Cell(value_2624)
                _roots.operands[-1].append(value_2625)
                with _roots.heap.scope_context:
                    try:
                        value_2626 = "paperclip-outline"
                        value_2627 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2626,))
                        value_2628 = _Cell(value_2627)
                        value_2629 = "regular"
                        value_2630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2629,))
                        value_2631 = _Cell(value_2630)
                        value_2632 = _Vector([value_2628, value_2631], 2)
                        local_t2p_l16689_e464971a08_2632 = _roots.bind(_Cell(value_2632))
                    finally:
                        _roots.heap.poll()
                    value_2634 = _roots.keep(local_t2p_l16689_e464971a08_2632)
                    value_2635 = _roots.keep(value_2634)
                value_2636 = _Cell(value_2635)
                _roots.operands[-1].append(value_2636)
                value_2637 = _Cell("productIcon")
                _roots.operands[-1].append(value_2637)
                value_2638 = _Cell(True)
                _roots.operands[-1].append(value_2638)
                value_2639 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2623, value_2625, value_2636, value_2637, value_2638)
                _roots.operands[-1].append(value_2639)
                value_2640 = _Cell(value_2639)
                _roots.operands[-1].append(value_2640)
                value_2641 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2612, value_2640)
            with _roots.heap.statement_context:
                value_2642 = state.global_packages_client_ui_primitives_src_icons__e14d9b2481.get()
                _roots.operands[-1].append(value_2642)
                value_2643 = _Cell(value_2642)
                _roots.operands[-1].append(value_2643)
                value_2644 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2644)
                value_2645 = _Cell("productIcon")
                _roots.operands[-1].append(value_2645)
                value_2646 = _Cell(2.0)
                _roots.operands[-1].append(value_2646)
                value_2647 = _Cell("")
                _roots.operands[-1].append(value_2647)
                value_2648 = _Cell(True)
                _roots.operands[-1].append(value_2648)
                value_2649 = _Cell(True)
                _roots.operands[-1].append(value_2649)
                def value_2650():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2650()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2651 = _roots.keep(value_2650())
                value_2652 = _Cell(value_2651)
                _roots.operands[-1].append(value_2652)
                value_2653 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2644, value_2645, value_2646, value_2647, value_2648, value_2649, value_2652)
                _roots.operands[-1].append(value_2653)
                value_2654 = _Cell(value_2653)
                _roots.operands[-1].append(value_2654)
                value_2655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2655)
                value_2656 = _Cell(value_2655)
                _roots.operands[-1].append(value_2656)
                with _roots.heap.scope_context:
                    try:
                        value_2657 = "paperclip-outline"
                        value_2658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2657,))
                        value_2659 = _Cell(value_2658)
                        value_2660 = "medium"
                        value_2661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2660,))
                        value_2662 = _Cell(value_2661)
                        value_2663 = _Vector([value_2659, value_2662], 2)
                        local_t2p_l16690_585291990a_2663 = _roots.bind(_Cell(value_2663))
                    finally:
                        _roots.heap.poll()
                    value_2665 = _roots.keep(local_t2p_l16690_585291990a_2663)
                    value_2666 = _roots.keep(value_2665)
                value_2667 = _Cell(value_2666)
                _roots.operands[-1].append(value_2667)
                value_2668 = _Cell("productIcon")
                _roots.operands[-1].append(value_2668)
                value_2669 = _Cell(True)
                _roots.operands[-1].append(value_2669)
                value_2670 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2654, value_2656, value_2667, value_2668, value_2669)
                _roots.operands[-1].append(value_2670)
                value_2671 = _Cell(value_2670)
                _roots.operands[-1].append(value_2671)
                value_2672 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2643, value_2671)
            with _roots.heap.statement_context:
                value_2673 = state.global_packages_client_ui_primitives_src_icons__531aca1d38.get()
                _roots.operands[-1].append(value_2673)
                value_2674 = _Cell(value_2673)
                _roots.operands[-1].append(value_2674)
                value_2675 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2675)
                value_2676 = _Cell("productIcon")
                _roots.operands[-1].append(value_2676)
                value_2677 = _Cell(2.0)
                _roots.operands[-1].append(value_2677)
                value_2678 = _Cell("")
                _roots.operands[-1].append(value_2678)
                value_2679 = _Cell(True)
                _roots.operands[-1].append(value_2679)
                value_2680 = _Cell(True)
                _roots.operands[-1].append(value_2680)
                def value_2681():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2681()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2682 = _roots.keep(value_2681())
                value_2683 = _Cell(value_2682)
                _roots.operands[-1].append(value_2683)
                value_2684 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2675, value_2676, value_2677, value_2678, value_2679, value_2680, value_2683)
                _roots.operands[-1].append(value_2684)
                value_2685 = _Cell(value_2684)
                _roots.operands[-1].append(value_2685)
                value_2686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2686)
                value_2687 = _Cell(value_2686)
                _roots.operands[-1].append(value_2687)
                with _roots.heap.scope_context:
                    try:
                        value_2688 = "loading-outline"
                        value_2689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2688,))
                        value_2690 = _Cell(value_2689)
                        value_2691 = "regular"
                        value_2692 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2691,))
                        value_2693 = _Cell(value_2692)
                        value_2694 = _Vector([value_2690, value_2693], 2)
                        local_t2p_l16691_6716adc76a_2694 = _roots.bind(_Cell(value_2694))
                    finally:
                        _roots.heap.poll()
                    value_2696 = _roots.keep(local_t2p_l16691_6716adc76a_2694)
                    value_2697 = _roots.keep(value_2696)
                value_2698 = _Cell(value_2697)
                _roots.operands[-1].append(value_2698)
                value_2699 = _Cell("productIcon")
                _roots.operands[-1].append(value_2699)
                value_2700 = _Cell(True)
                _roots.operands[-1].append(value_2700)
                value_2701 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2685, value_2687, value_2698, value_2699, value_2700)
                _roots.operands[-1].append(value_2701)
                value_2702 = _Cell(value_2701)
                _roots.operands[-1].append(value_2702)
                value_2703 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2674, value_2702)
            with _roots.heap.statement_context:
                value_2704 = state.global_packages_client_ui_primitives_src_icons__b584de9c18.get()
                _roots.operands[-1].append(value_2704)
                value_2705 = _Cell(value_2704)
                _roots.operands[-1].append(value_2705)
                value_2706 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2706)
                value_2707 = _Cell("productIcon")
                _roots.operands[-1].append(value_2707)
                value_2708 = _Cell(2.0)
                _roots.operands[-1].append(value_2708)
                value_2709 = _Cell("")
                _roots.operands[-1].append(value_2709)
                value_2710 = _Cell(True)
                _roots.operands[-1].append(value_2710)
                value_2711 = _Cell(True)
                _roots.operands[-1].append(value_2711)
                def value_2712():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2712()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2713 = _roots.keep(value_2712())
                value_2714 = _Cell(value_2713)
                _roots.operands[-1].append(value_2714)
                value_2715 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2706, value_2707, value_2708, value_2709, value_2710, value_2711, value_2714)
                _roots.operands[-1].append(value_2715)
                value_2716 = _Cell(value_2715)
                _roots.operands[-1].append(value_2716)
                value_2717 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2717)
                value_2718 = _Cell(value_2717)
                _roots.operands[-1].append(value_2718)
                with _roots.heap.scope_context:
                    try:
                        value_2719 = "loading-outline"
                        value_2720 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2719,))
                        value_2721 = _Cell(value_2720)
                        value_2722 = "medium"
                        value_2723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2722,))
                        value_2724 = _Cell(value_2723)
                        value_2725 = _Vector([value_2721, value_2724], 2)
                        local_t2p_l16692_deebb9e4ce_2725 = _roots.bind(_Cell(value_2725))
                    finally:
                        _roots.heap.poll()
                    value_2727 = _roots.keep(local_t2p_l16692_deebb9e4ce_2725)
                    value_2728 = _roots.keep(value_2727)
                value_2729 = _Cell(value_2728)
                _roots.operands[-1].append(value_2729)
                value_2730 = _Cell("productIcon")
                _roots.operands[-1].append(value_2730)
                value_2731 = _Cell(True)
                _roots.operands[-1].append(value_2731)
                value_2732 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2716, value_2718, value_2729, value_2730, value_2731)
                _roots.operands[-1].append(value_2732)
                value_2733 = _Cell(value_2732)
                _roots.operands[-1].append(value_2733)
                value_2734 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2705, value_2733)
            with _roots.heap.statement_context:
                value_2735 = state.global_packages_client_ui_primitives_src_icons__44326a9155.get()
                _roots.operands[-1].append(value_2735)
                value_2736 = _Cell(value_2735)
                _roots.operands[-1].append(value_2736)
                value_2737 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2737)
                value_2738 = _Cell("productIcon")
                _roots.operands[-1].append(value_2738)
                value_2739 = _Cell(2.0)
                _roots.operands[-1].append(value_2739)
                value_2740 = _Cell("")
                _roots.operands[-1].append(value_2740)
                value_2741 = _Cell(True)
                _roots.operands[-1].append(value_2741)
                value_2742 = _Cell(True)
                _roots.operands[-1].append(value_2742)
                def value_2743():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2743()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2744 = _roots.keep(value_2743())
                value_2745 = _Cell(value_2744)
                _roots.operands[-1].append(value_2745)
                value_2746 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2737, value_2738, value_2739, value_2740, value_2741, value_2742, value_2745)
                _roots.operands[-1].append(value_2746)
                value_2747 = _Cell(value_2746)
                _roots.operands[-1].append(value_2747)
                value_2748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2748)
                value_2749 = _Cell(value_2748)
                _roots.operands[-1].append(value_2749)
                with _roots.heap.scope_context:
                    try:
                        value_2750 = "download-outline"
                        value_2751 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2750,))
                        value_2752 = _Cell(value_2751)
                        value_2753 = "regular"
                        value_2754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2753,))
                        value_2755 = _Cell(value_2754)
                        value_2756 = _Vector([value_2752, value_2755], 2)
                        local_t2p_l16693_eb8df28440_2756 = _roots.bind(_Cell(value_2756))
                    finally:
                        _roots.heap.poll()
                    value_2758 = _roots.keep(local_t2p_l16693_eb8df28440_2756)
                    value_2759 = _roots.keep(value_2758)
                value_2760 = _Cell(value_2759)
                _roots.operands[-1].append(value_2760)
                value_2761 = _Cell("productIcon")
                _roots.operands[-1].append(value_2761)
                value_2762 = _Cell(True)
                _roots.operands[-1].append(value_2762)
                value_2763 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2747, value_2749, value_2760, value_2761, value_2762)
                _roots.operands[-1].append(value_2763)
                value_2764 = _Cell(value_2763)
                _roots.operands[-1].append(value_2764)
                value_2765 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2736, value_2764)
            with _roots.heap.statement_context:
                value_2766 = state.global_packages_client_ui_primitives_src_icons__07f9def897.get()
                _roots.operands[-1].append(value_2766)
                value_2767 = _Cell(value_2766)
                _roots.operands[-1].append(value_2767)
                value_2768 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2768)
                value_2769 = _Cell("productIcon")
                _roots.operands[-1].append(value_2769)
                value_2770 = _Cell(2.0)
                _roots.operands[-1].append(value_2770)
                value_2771 = _Cell("")
                _roots.operands[-1].append(value_2771)
                value_2772 = _Cell(True)
                _roots.operands[-1].append(value_2772)
                value_2773 = _Cell(True)
                _roots.operands[-1].append(value_2773)
                def value_2774():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2774()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2775 = _roots.keep(value_2774())
                value_2776 = _Cell(value_2775)
                _roots.operands[-1].append(value_2776)
                value_2777 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2768, value_2769, value_2770, value_2771, value_2772, value_2773, value_2776)
                _roots.operands[-1].append(value_2777)
                value_2778 = _Cell(value_2777)
                _roots.operands[-1].append(value_2778)
                value_2779 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2779)
                value_2780 = _Cell(value_2779)
                _roots.operands[-1].append(value_2780)
                with _roots.heap.scope_context:
                    try:
                        value_2781 = "download-outline"
                        value_2782 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2781,))
                        value_2783 = _Cell(value_2782)
                        value_2784 = "medium"
                        value_2785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2784,))
                        value_2786 = _Cell(value_2785)
                        value_2787 = _Vector([value_2783, value_2786], 2)
                        local_t2p_l16694_04502c7198_2787 = _roots.bind(_Cell(value_2787))
                    finally:
                        _roots.heap.poll()
                    value_2789 = _roots.keep(local_t2p_l16694_04502c7198_2787)
                    value_2790 = _roots.keep(value_2789)
                value_2791 = _Cell(value_2790)
                _roots.operands[-1].append(value_2791)
                value_2792 = _Cell("productIcon")
                _roots.operands[-1].append(value_2792)
                value_2793 = _Cell(True)
                _roots.operands[-1].append(value_2793)
                value_2794 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2778, value_2780, value_2791, value_2792, value_2793)
                _roots.operands[-1].append(value_2794)
                value_2795 = _Cell(value_2794)
                _roots.operands[-1].append(value_2795)
                value_2796 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2767, value_2795)
            with _roots.heap.statement_context:
                value_2797 = state.global_packages_client_ui_primitives_src_icons__b963d51e53.get()
                _roots.operands[-1].append(value_2797)
                value_2798 = _Cell(value_2797)
                _roots.operands[-1].append(value_2798)
                value_2799 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2799)
                value_2800 = _Cell("productIcon")
                _roots.operands[-1].append(value_2800)
                value_2801 = _Cell(2.0)
                _roots.operands[-1].append(value_2801)
                value_2802 = _Cell("")
                _roots.operands[-1].append(value_2802)
                value_2803 = _Cell(True)
                _roots.operands[-1].append(value_2803)
                value_2804 = _Cell(True)
                _roots.operands[-1].append(value_2804)
                def value_2805():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2805()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2806 = _roots.keep(value_2805())
                value_2807 = _Cell(value_2806)
                _roots.operands[-1].append(value_2807)
                value_2808 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2799, value_2800, value_2801, value_2802, value_2803, value_2804, value_2807)
                _roots.operands[-1].append(value_2808)
                value_2809 = _Cell(value_2808)
                _roots.operands[-1].append(value_2809)
                value_2810 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2810)
                value_2811 = _Cell(value_2810)
                _roots.operands[-1].append(value_2811)
                with _roots.heap.scope_context:
                    try:
                        value_2812 = "play-outline"
                        value_2813 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2812,))
                        value_2814 = _Cell(value_2813)
                        value_2815 = "regular"
                        value_2816 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2815,))
                        value_2817 = _Cell(value_2816)
                        value_2818 = _Vector([value_2814, value_2817], 2)
                        local_t2p_l16695_a1bdf94d40_2818 = _roots.bind(_Cell(value_2818))
                    finally:
                        _roots.heap.poll()
                    value_2820 = _roots.keep(local_t2p_l16695_a1bdf94d40_2818)
                    value_2821 = _roots.keep(value_2820)
                value_2822 = _Cell(value_2821)
                _roots.operands[-1].append(value_2822)
                value_2823 = _Cell("productIcon")
                _roots.operands[-1].append(value_2823)
                value_2824 = _Cell(True)
                _roots.operands[-1].append(value_2824)
                value_2825 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2809, value_2811, value_2822, value_2823, value_2824)
                _roots.operands[-1].append(value_2825)
                value_2826 = _Cell(value_2825)
                _roots.operands[-1].append(value_2826)
                value_2827 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2798, value_2826)
            with _roots.heap.statement_context:
                value_2828 = state.global_packages_client_ui_primitives_src_icons__1e9d5c7708.get()
                _roots.operands[-1].append(value_2828)
                value_2829 = _Cell(value_2828)
                _roots.operands[-1].append(value_2829)
                value_2830 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2830)
                value_2831 = _Cell("productIcon")
                _roots.operands[-1].append(value_2831)
                value_2832 = _Cell(2.0)
                _roots.operands[-1].append(value_2832)
                value_2833 = _Cell("")
                _roots.operands[-1].append(value_2833)
                value_2834 = _Cell(True)
                _roots.operands[-1].append(value_2834)
                value_2835 = _Cell(True)
                _roots.operands[-1].append(value_2835)
                def value_2836():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2836()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2837 = _roots.keep(value_2836())
                value_2838 = _Cell(value_2837)
                _roots.operands[-1].append(value_2838)
                value_2839 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2830, value_2831, value_2832, value_2833, value_2834, value_2835, value_2838)
                _roots.operands[-1].append(value_2839)
                value_2840 = _Cell(value_2839)
                _roots.operands[-1].append(value_2840)
                value_2841 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2841)
                value_2842 = _Cell(value_2841)
                _roots.operands[-1].append(value_2842)
                with _roots.heap.scope_context:
                    try:
                        value_2843 = "play-outline"
                        value_2844 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2843,))
                        value_2845 = _Cell(value_2844)
                        value_2846 = "medium"
                        value_2847 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2846,))
                        value_2848 = _Cell(value_2847)
                        value_2849 = _Vector([value_2845, value_2848], 2)
                        local_t2p_l16696_e4008549e1_2849 = _roots.bind(_Cell(value_2849))
                    finally:
                        _roots.heap.poll()
                    value_2851 = _roots.keep(local_t2p_l16696_e4008549e1_2849)
                    value_2852 = _roots.keep(value_2851)
                value_2853 = _Cell(value_2852)
                _roots.operands[-1].append(value_2853)
                value_2854 = _Cell("productIcon")
                _roots.operands[-1].append(value_2854)
                value_2855 = _Cell(True)
                _roots.operands[-1].append(value_2855)
                value_2856 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2840, value_2842, value_2853, value_2854, value_2855)
                _roots.operands[-1].append(value_2856)
                value_2857 = _Cell(value_2856)
                _roots.operands[-1].append(value_2857)
                value_2858 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2829, value_2857)
            with _roots.heap.statement_context:
                value_2859 = state.global_packages_client_ui_primitives_src_icons__058e744feb.get()
                _roots.operands[-1].append(value_2859)
                value_2860 = _Cell(value_2859)
                _roots.operands[-1].append(value_2860)
                value_2861 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2861)
                value_2862 = _Cell("productIcon")
                _roots.operands[-1].append(value_2862)
                value_2863 = _Cell(2.0)
                _roots.operands[-1].append(value_2863)
                value_2864 = _Cell("")
                _roots.operands[-1].append(value_2864)
                value_2865 = _Cell(True)
                _roots.operands[-1].append(value_2865)
                value_2866 = _Cell(True)
                _roots.operands[-1].append(value_2866)
                def value_2867():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2867()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2868 = _roots.keep(value_2867())
                value_2869 = _Cell(value_2868)
                _roots.operands[-1].append(value_2869)
                value_2870 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2861, value_2862, value_2863, value_2864, value_2865, value_2866, value_2869)
                _roots.operands[-1].append(value_2870)
                value_2871 = _Cell(value_2870)
                _roots.operands[-1].append(value_2871)
                value_2872 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2872)
                value_2873 = _Cell(value_2872)
                _roots.operands[-1].append(value_2873)
                with _roots.heap.scope_context:
                    try:
                        value_2874 = "pause-outline"
                        value_2875 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2874,))
                        value_2876 = _Cell(value_2875)
                        value_2877 = "regular"
                        value_2878 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2877,))
                        value_2879 = _Cell(value_2878)
                        value_2880 = _Vector([value_2876, value_2879], 2)
                        local_t2p_l16697_26d714470f_2880 = _roots.bind(_Cell(value_2880))
                    finally:
                        _roots.heap.poll()
                    value_2882 = _roots.keep(local_t2p_l16697_26d714470f_2880)
                    value_2883 = _roots.keep(value_2882)
                value_2884 = _Cell(value_2883)
                _roots.operands[-1].append(value_2884)
                value_2885 = _Cell("productIcon")
                _roots.operands[-1].append(value_2885)
                value_2886 = _Cell(True)
                _roots.operands[-1].append(value_2886)
                value_2887 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2871, value_2873, value_2884, value_2885, value_2886)
                _roots.operands[-1].append(value_2887)
                value_2888 = _Cell(value_2887)
                _roots.operands[-1].append(value_2888)
                value_2889 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2860, value_2888)
            with _roots.heap.statement_context:
                value_2890 = state.global_packages_client_ui_primitives_src_icons__daa54bd8f5.get()
                _roots.operands[-1].append(value_2890)
                value_2891 = _Cell(value_2890)
                _roots.operands[-1].append(value_2891)
                value_2892 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2892)
                value_2893 = _Cell("productIcon")
                _roots.operands[-1].append(value_2893)
                value_2894 = _Cell(2.0)
                _roots.operands[-1].append(value_2894)
                value_2895 = _Cell("")
                _roots.operands[-1].append(value_2895)
                value_2896 = _Cell(True)
                _roots.operands[-1].append(value_2896)
                value_2897 = _Cell(True)
                _roots.operands[-1].append(value_2897)
                def value_2898():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2898()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2899 = _roots.keep(value_2898())
                value_2900 = _Cell(value_2899)
                _roots.operands[-1].append(value_2900)
                value_2901 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2892, value_2893, value_2894, value_2895, value_2896, value_2897, value_2900)
                _roots.operands[-1].append(value_2901)
                value_2902 = _Cell(value_2901)
                _roots.operands[-1].append(value_2902)
                value_2903 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2903)
                value_2904 = _Cell(value_2903)
                _roots.operands[-1].append(value_2904)
                with _roots.heap.scope_context:
                    try:
                        value_2905 = "pause-outline"
                        value_2906 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2905,))
                        value_2907 = _Cell(value_2906)
                        value_2908 = "medium"
                        value_2909 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2908,))
                        value_2910 = _Cell(value_2909)
                        value_2911 = _Vector([value_2907, value_2910], 2)
                        local_t2p_l16698_fba129784c_2911 = _roots.bind(_Cell(value_2911))
                    finally:
                        _roots.heap.poll()
                    value_2913 = _roots.keep(local_t2p_l16698_fba129784c_2911)
                    value_2914 = _roots.keep(value_2913)
                value_2915 = _Cell(value_2914)
                _roots.operands[-1].append(value_2915)
                value_2916 = _Cell("productIcon")
                _roots.operands[-1].append(value_2916)
                value_2917 = _Cell(True)
                _roots.operands[-1].append(value_2917)
                value_2918 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2902, value_2904, value_2915, value_2916, value_2917)
                _roots.operands[-1].append(value_2918)
                value_2919 = _Cell(value_2918)
                _roots.operands[-1].append(value_2919)
                value_2920 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2891, value_2919)
            with _roots.heap.statement_context:
                value_2921 = state.global_packages_client_ui_primitives_src_icons__4d7e6eeb19.get()
                _roots.operands[-1].append(value_2921)
                value_2922 = _Cell(value_2921)
                _roots.operands[-1].append(value_2922)
                value_2923 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2923)
                value_2924 = _Cell("productIcon")
                _roots.operands[-1].append(value_2924)
                value_2925 = _Cell(2.0)
                _roots.operands[-1].append(value_2925)
                value_2926 = _Cell("")
                _roots.operands[-1].append(value_2926)
                value_2927 = _Cell(True)
                _roots.operands[-1].append(value_2927)
                value_2928 = _Cell(True)
                _roots.operands[-1].append(value_2928)
                def value_2929():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2929()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2930 = _roots.keep(value_2929())
                value_2931 = _Cell(value_2930)
                _roots.operands[-1].append(value_2931)
                value_2932 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2923, value_2924, value_2925, value_2926, value_2927, value_2928, value_2931)
                _roots.operands[-1].append(value_2932)
                value_2933 = _Cell(value_2932)
                _roots.operands[-1].append(value_2933)
                value_2934 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2934)
                value_2935 = _Cell(value_2934)
                _roots.operands[-1].append(value_2935)
                with _roots.heap.scope_context:
                    try:
                        value_2936 = "fullscreen-outline"
                        value_2937 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2936,))
                        value_2938 = _Cell(value_2937)
                        value_2939 = "regular"
                        value_2940 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2939,))
                        value_2941 = _Cell(value_2940)
                        value_2942 = _Vector([value_2938, value_2941], 2)
                        local_t2p_l16699_f1abc6713f_2942 = _roots.bind(_Cell(value_2942))
                    finally:
                        _roots.heap.poll()
                    value_2944 = _roots.keep(local_t2p_l16699_f1abc6713f_2942)
                    value_2945 = _roots.keep(value_2944)
                value_2946 = _Cell(value_2945)
                _roots.operands[-1].append(value_2946)
                value_2947 = _Cell("productIcon")
                _roots.operands[-1].append(value_2947)
                value_2948 = _Cell(True)
                _roots.operands[-1].append(value_2948)
                value_2949 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2933, value_2935, value_2946, value_2947, value_2948)
                _roots.operands[-1].append(value_2949)
                value_2950 = _Cell(value_2949)
                _roots.operands[-1].append(value_2950)
                value_2951 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2922, value_2950)
            with _roots.heap.statement_context:
                value_2952 = state.global_packages_client_ui_primitives_src_icons__9b8e15f6da.get()
                _roots.operands[-1].append(value_2952)
                value_2953 = _Cell(value_2952)
                _roots.operands[-1].append(value_2953)
                value_2954 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2954)
                value_2955 = _Cell("productIcon")
                _roots.operands[-1].append(value_2955)
                value_2956 = _Cell(2.0)
                _roots.operands[-1].append(value_2956)
                value_2957 = _Cell("")
                _roots.operands[-1].append(value_2957)
                value_2958 = _Cell(True)
                _roots.operands[-1].append(value_2958)
                value_2959 = _Cell(True)
                _roots.operands[-1].append(value_2959)
                def value_2960():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2960()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2961 = _roots.keep(value_2960())
                value_2962 = _Cell(value_2961)
                _roots.operands[-1].append(value_2962)
                value_2963 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2954, value_2955, value_2956, value_2957, value_2958, value_2959, value_2962)
                _roots.operands[-1].append(value_2963)
                value_2964 = _Cell(value_2963)
                _roots.operands[-1].append(value_2964)
                value_2965 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2965)
                value_2966 = _Cell(value_2965)
                _roots.operands[-1].append(value_2966)
                with _roots.heap.scope_context:
                    try:
                        value_2967 = "fullscreen-outline"
                        value_2968 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2967,))
                        value_2969 = _Cell(value_2968)
                        value_2970 = "medium"
                        value_2971 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2970,))
                        value_2972 = _Cell(value_2971)
                        value_2973 = _Vector([value_2969, value_2972], 2)
                        local_t2p_l16700_6af1f478d8_2973 = _roots.bind(_Cell(value_2973))
                    finally:
                        _roots.heap.poll()
                    value_2975 = _roots.keep(local_t2p_l16700_6af1f478d8_2973)
                    value_2976 = _roots.keep(value_2975)
                value_2977 = _Cell(value_2976)
                _roots.operands[-1].append(value_2977)
                value_2978 = _Cell("productIcon")
                _roots.operands[-1].append(value_2978)
                value_2979 = _Cell(True)
                _roots.operands[-1].append(value_2979)
                value_2980 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2964, value_2966, value_2977, value_2978, value_2979)
                _roots.operands[-1].append(value_2980)
                value_2981 = _Cell(value_2980)
                _roots.operands[-1].append(value_2981)
                value_2982 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2953, value_2981)
            with _roots.heap.statement_context:
                value_2983 = state.global_packages_client_ui_primitives_src_icons__d6ad1c836a.get()
                _roots.operands[-1].append(value_2983)
                value_2984 = _Cell(value_2983)
                _roots.operands[-1].append(value_2984)
                value_2985 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_2985)
                value_2986 = _Cell("productIcon")
                _roots.operands[-1].append(value_2986)
                value_2987 = _Cell(2.0)
                _roots.operands[-1].append(value_2987)
                value_2988 = _Cell("")
                _roots.operands[-1].append(value_2988)
                value_2989 = _Cell(True)
                _roots.operands[-1].append(value_2989)
                value_2990 = _Cell(True)
                _roots.operands[-1].append(value_2990)
                def value_2991():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2991()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_2992 = _roots.keep(value_2991())
                value_2993 = _Cell(value_2992)
                _roots.operands[-1].append(value_2993)
                value_2994 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_2985, value_2986, value_2987, value_2988, value_2989, value_2990, value_2993)
                _roots.operands[-1].append(value_2994)
                value_2995 = _Cell(value_2994)
                _roots.operands[-1].append(value_2995)
                value_2996 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_2996)
                value_2997 = _Cell(value_2996)
                _roots.operands[-1].append(value_2997)
                with _roots.heap.scope_context:
                    try:
                        value_2998 = "code-outline"
                        value_2999 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_2998,))
                        value_3000 = _Cell(value_2999)
                        value_3001 = "regular"
                        value_3002 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3001,))
                        value_3003 = _Cell(value_3002)
                        value_3004 = _Vector([value_3000, value_3003], 2)
                        local_t2p_l16701_9f1f5afeef_3004 = _roots.bind(_Cell(value_3004))
                    finally:
                        _roots.heap.poll()
                    value_3006 = _roots.keep(local_t2p_l16701_9f1f5afeef_3004)
                    value_3007 = _roots.keep(value_3006)
                value_3008 = _Cell(value_3007)
                _roots.operands[-1].append(value_3008)
                value_3009 = _Cell("productIcon")
                _roots.operands[-1].append(value_3009)
                value_3010 = _Cell(True)
                _roots.operands[-1].append(value_3010)
                value_3011 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_2995, value_2997, value_3008, value_3009, value_3010)
                _roots.operands[-1].append(value_3011)
                value_3012 = _Cell(value_3011)
                _roots.operands[-1].append(value_3012)
                value_3013 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2984, value_3012)
            with _roots.heap.statement_context:
                value_3014 = state.global_packages_client_ui_primitives_src_icons__d1137305f0.get()
                _roots.operands[-1].append(value_3014)
                value_3015 = _Cell(value_3014)
                _roots.operands[-1].append(value_3015)
                value_3016 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3016)
                value_3017 = _Cell("productIcon")
                _roots.operands[-1].append(value_3017)
                value_3018 = _Cell(2.0)
                _roots.operands[-1].append(value_3018)
                value_3019 = _Cell("")
                _roots.operands[-1].append(value_3019)
                value_3020 = _Cell(True)
                _roots.operands[-1].append(value_3020)
                value_3021 = _Cell(True)
                _roots.operands[-1].append(value_3021)
                def value_3022():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3022()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3023 = _roots.keep(value_3022())
                value_3024 = _Cell(value_3023)
                _roots.operands[-1].append(value_3024)
                value_3025 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3016, value_3017, value_3018, value_3019, value_3020, value_3021, value_3024)
                _roots.operands[-1].append(value_3025)
                value_3026 = _Cell(value_3025)
                _roots.operands[-1].append(value_3026)
                value_3027 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3027)
                value_3028 = _Cell(value_3027)
                _roots.operands[-1].append(value_3028)
                with _roots.heap.scope_context:
                    try:
                        value_3029 = "code-outline"
                        value_3030 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3029,))
                        value_3031 = _Cell(value_3030)
                        value_3032 = "medium"
                        value_3033 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3032,))
                        value_3034 = _Cell(value_3033)
                        value_3035 = _Vector([value_3031, value_3034], 2)
                        local_t2p_l16702_f3be15ded7_3035 = _roots.bind(_Cell(value_3035))
                    finally:
                        _roots.heap.poll()
                    value_3037 = _roots.keep(local_t2p_l16702_f3be15ded7_3035)
                    value_3038 = _roots.keep(value_3037)
                value_3039 = _Cell(value_3038)
                _roots.operands[-1].append(value_3039)
                value_3040 = _Cell("productIcon")
                _roots.operands[-1].append(value_3040)
                value_3041 = _Cell(True)
                _roots.operands[-1].append(value_3041)
                value_3042 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3026, value_3028, value_3039, value_3040, value_3041)
                _roots.operands[-1].append(value_3042)
                value_3043 = _Cell(value_3042)
                _roots.operands[-1].append(value_3043)
                value_3044 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3015, value_3043)
            with _roots.heap.statement_context:
                value_3045 = state.global_packages_client_ui_primitives_src_icons__1d838e0a9d.get()
                _roots.operands[-1].append(value_3045)
                value_3046 = _Cell(value_3045)
                _roots.operands[-1].append(value_3046)
                value_3047 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3047)
                value_3048 = _Cell("productIcon")
                _roots.operands[-1].append(value_3048)
                value_3049 = _Cell(2.0)
                _roots.operands[-1].append(value_3049)
                value_3050 = _Cell("")
                _roots.operands[-1].append(value_3050)
                value_3051 = _Cell(True)
                _roots.operands[-1].append(value_3051)
                value_3052 = _Cell(True)
                _roots.operands[-1].append(value_3052)
                def value_3053():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3053()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3054 = _roots.keep(value_3053())
                value_3055 = _Cell(value_3054)
                _roots.operands[-1].append(value_3055)
                value_3056 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3047, value_3048, value_3049, value_3050, value_3051, value_3052, value_3055)
                _roots.operands[-1].append(value_3056)
                value_3057 = _Cell(value_3056)
                _roots.operands[-1].append(value_3057)
                value_3058 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3058)
                value_3059 = _Cell(value_3058)
                _roots.operands[-1].append(value_3059)
                with _roots.heap.scope_context:
                    try:
                        value_3060 = "cordis-plugin-outline"
                        value_3061 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3060,))
                        value_3062 = _Cell(value_3061)
                        value_3063 = "regular"
                        value_3064 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3063,))
                        value_3065 = _Cell(value_3064)
                        value_3066 = _Vector([value_3062, value_3065], 2)
                        local_t2p_l16703_ff3af741b0_3066 = _roots.bind(_Cell(value_3066))
                    finally:
                        _roots.heap.poll()
                    value_3068 = _roots.keep(local_t2p_l16703_ff3af741b0_3066)
                    value_3069 = _roots.keep(value_3068)
                value_3070 = _Cell(value_3069)
                _roots.operands[-1].append(value_3070)
                value_3071 = _Cell("productIcon")
                _roots.operands[-1].append(value_3071)
                value_3072 = _Cell(True)
                _roots.operands[-1].append(value_3072)
                value_3073 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3057, value_3059, value_3070, value_3071, value_3072)
                _roots.operands[-1].append(value_3073)
                value_3074 = _Cell(value_3073)
                _roots.operands[-1].append(value_3074)
                value_3075 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3046, value_3074)
            with _roots.heap.statement_context:
                value_3076 = state.global_packages_client_ui_primitives_src_icons__4684123a5e.get()
                _roots.operands[-1].append(value_3076)
                value_3077 = _Cell(value_3076)
                _roots.operands[-1].append(value_3077)
                value_3078 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3078)
                value_3079 = _Cell("productIcon")
                _roots.operands[-1].append(value_3079)
                value_3080 = _Cell(2.0)
                _roots.operands[-1].append(value_3080)
                value_3081 = _Cell("")
                _roots.operands[-1].append(value_3081)
                value_3082 = _Cell(True)
                _roots.operands[-1].append(value_3082)
                value_3083 = _Cell(True)
                _roots.operands[-1].append(value_3083)
                def value_3084():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3084()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3085 = _roots.keep(value_3084())
                value_3086 = _Cell(value_3085)
                _roots.operands[-1].append(value_3086)
                value_3087 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3078, value_3079, value_3080, value_3081, value_3082, value_3083, value_3086)
                _roots.operands[-1].append(value_3087)
                value_3088 = _Cell(value_3087)
                _roots.operands[-1].append(value_3088)
                value_3089 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3089)
                value_3090 = _Cell(value_3089)
                _roots.operands[-1].append(value_3090)
                with _roots.heap.scope_context:
                    try:
                        value_3091 = "cordis-plugin-outline"
                        value_3092 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3091,))
                        value_3093 = _Cell(value_3092)
                        value_3094 = "medium"
                        value_3095 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3094,))
                        value_3096 = _Cell(value_3095)
                        value_3097 = _Vector([value_3093, value_3096], 2)
                        local_t2p_l16704_40c1767b64_3097 = _roots.bind(_Cell(value_3097))
                    finally:
                        _roots.heap.poll()
                    value_3099 = _roots.keep(local_t2p_l16704_40c1767b64_3097)
                    value_3100 = _roots.keep(value_3099)
                value_3101 = _Cell(value_3100)
                _roots.operands[-1].append(value_3101)
                value_3102 = _Cell("productIcon")
                _roots.operands[-1].append(value_3102)
                value_3103 = _Cell(True)
                _roots.operands[-1].append(value_3103)
                value_3104 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3088, value_3090, value_3101, value_3102, value_3103)
                _roots.operands[-1].append(value_3104)
                value_3105 = _Cell(value_3104)
                _roots.operands[-1].append(value_3105)
                value_3106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3077, value_3105)
            with _roots.heap.statement_context:
                value_3107 = state.global_packages_client_ui_primitives_src_icons__169312e7ba.get()
                _roots.operands[-1].append(value_3107)
                value_3108 = _Cell(value_3107)
                _roots.operands[-1].append(value_3108)
                value_3109 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3109)
                value_3110 = _Cell("productIcon")
                _roots.operands[-1].append(value_3110)
                value_3111 = _Cell(2.0)
                _roots.operands[-1].append(value_3111)
                value_3112 = _Cell("")
                _roots.operands[-1].append(value_3112)
                value_3113 = _Cell(True)
                _roots.operands[-1].append(value_3113)
                value_3114 = _Cell(True)
                _roots.operands[-1].append(value_3114)
                def value_3115():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3115()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3116 = _roots.keep(value_3115())
                value_3117 = _Cell(value_3116)
                _roots.operands[-1].append(value_3117)
                value_3118 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3109, value_3110, value_3111, value_3112, value_3113, value_3114, value_3117)
                _roots.operands[-1].append(value_3118)
                value_3119 = _Cell(value_3118)
                _roots.operands[-1].append(value_3119)
                value_3120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3120)
                value_3121 = _Cell(value_3120)
                _roots.operands[-1].append(value_3121)
                with _roots.heap.scope_context:
                    try:
                        value_3122 = "api-outline"
                        value_3123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3122,))
                        value_3124 = _Cell(value_3123)
                        value_3125 = "regular"
                        value_3126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3125,))
                        value_3127 = _Cell(value_3126)
                        value_3128 = _Vector([value_3124, value_3127], 2)
                        local_t2p_l16705_bd50b67eda_3128 = _roots.bind(_Cell(value_3128))
                    finally:
                        _roots.heap.poll()
                    value_3130 = _roots.keep(local_t2p_l16705_bd50b67eda_3128)
                    value_3131 = _roots.keep(value_3130)
                value_3132 = _Cell(value_3131)
                _roots.operands[-1].append(value_3132)
                value_3133 = _Cell("productIcon")
                _roots.operands[-1].append(value_3133)
                value_3134 = _Cell(True)
                _roots.operands[-1].append(value_3134)
                value_3135 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3119, value_3121, value_3132, value_3133, value_3134)
                _roots.operands[-1].append(value_3135)
                value_3136 = _Cell(value_3135)
                _roots.operands[-1].append(value_3136)
                value_3137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3108, value_3136)
            with _roots.heap.statement_context:
                value_3138 = state.global_packages_client_ui_primitives_src_icons__6dbac9b36d.get()
                _roots.operands[-1].append(value_3138)
                value_3139 = _Cell(value_3138)
                _roots.operands[-1].append(value_3139)
                value_3140 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3140)
                value_3141 = _Cell("productIcon")
                _roots.operands[-1].append(value_3141)
                value_3142 = _Cell(2.0)
                _roots.operands[-1].append(value_3142)
                value_3143 = _Cell("")
                _roots.operands[-1].append(value_3143)
                value_3144 = _Cell(True)
                _roots.operands[-1].append(value_3144)
                value_3145 = _Cell(True)
                _roots.operands[-1].append(value_3145)
                def value_3146():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3146()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3147 = _roots.keep(value_3146())
                value_3148 = _Cell(value_3147)
                _roots.operands[-1].append(value_3148)
                value_3149 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3140, value_3141, value_3142, value_3143, value_3144, value_3145, value_3148)
                _roots.operands[-1].append(value_3149)
                value_3150 = _Cell(value_3149)
                _roots.operands[-1].append(value_3150)
                value_3151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3151)
                value_3152 = _Cell(value_3151)
                _roots.operands[-1].append(value_3152)
                with _roots.heap.scope_context:
                    try:
                        value_3153 = "api-outline"
                        value_3154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3153,))
                        value_3155 = _Cell(value_3154)
                        value_3156 = "medium"
                        value_3157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3156,))
                        value_3158 = _Cell(value_3157)
                        value_3159 = _Vector([value_3155, value_3158], 2)
                        local_t2p_l16706_f4640cac33_3159 = _roots.bind(_Cell(value_3159))
                    finally:
                        _roots.heap.poll()
                    value_3161 = _roots.keep(local_t2p_l16706_f4640cac33_3159)
                    value_3162 = _roots.keep(value_3161)
                value_3163 = _Cell(value_3162)
                _roots.operands[-1].append(value_3163)
                value_3164 = _Cell("productIcon")
                _roots.operands[-1].append(value_3164)
                value_3165 = _Cell(True)
                _roots.operands[-1].append(value_3165)
                value_3166 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3150, value_3152, value_3163, value_3164, value_3165)
                _roots.operands[-1].append(value_3166)
                value_3167 = _Cell(value_3166)
                _roots.operands[-1].append(value_3167)
                value_3168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3139, value_3167)
            with _roots.heap.statement_context:
                value_3169 = state.global_packages_client_ui_primitives_src_icons__8ecb89d60d.get()
                _roots.operands[-1].append(value_3169)
                value_3170 = _Cell(value_3169)
                _roots.operands[-1].append(value_3170)
                value_3171 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3171)
                value_3172 = _Cell("productIcon")
                _roots.operands[-1].append(value_3172)
                value_3173 = _Cell(2.0)
                _roots.operands[-1].append(value_3173)
                value_3174 = _Cell("")
                _roots.operands[-1].append(value_3174)
                value_3175 = _Cell(True)
                _roots.operands[-1].append(value_3175)
                value_3176 = _Cell(True)
                _roots.operands[-1].append(value_3176)
                def value_3177():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3177()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3178 = _roots.keep(value_3177())
                value_3179 = _Cell(value_3178)
                _roots.operands[-1].append(value_3179)
                value_3180 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3171, value_3172, value_3173, value_3174, value_3175, value_3176, value_3179)
                _roots.operands[-1].append(value_3180)
                value_3181 = _Cell(value_3180)
                _roots.operands[-1].append(value_3181)
                value_3182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3182)
                value_3183 = _Cell(value_3182)
                _roots.operands[-1].append(value_3183)
                with _roots.heap.scope_context:
                    try:
                        value_3184 = "personalization-outline"
                        value_3185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3184,))
                        value_3186 = _Cell(value_3185)
                        value_3187 = "regular"
                        value_3188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3187,))
                        value_3189 = _Cell(value_3188)
                        value_3190 = _Vector([value_3186, value_3189], 2)
                        local_t2p_l16707_cc006e763d_3190 = _roots.bind(_Cell(value_3190))
                    finally:
                        _roots.heap.poll()
                    value_3192 = _roots.keep(local_t2p_l16707_cc006e763d_3190)
                    value_3193 = _roots.keep(value_3192)
                value_3194 = _Cell(value_3193)
                _roots.operands[-1].append(value_3194)
                value_3195 = _Cell("productIcon")
                _roots.operands[-1].append(value_3195)
                value_3196 = _Cell(True)
                _roots.operands[-1].append(value_3196)
                value_3197 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3181, value_3183, value_3194, value_3195, value_3196)
                _roots.operands[-1].append(value_3197)
                value_3198 = _Cell(value_3197)
                _roots.operands[-1].append(value_3198)
                value_3199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3170, value_3198)
            with _roots.heap.statement_context:
                value_3200 = state.global_packages_client_ui_primitives_src_icons__a1672a8567.get()
                _roots.operands[-1].append(value_3200)
                value_3201 = _Cell(value_3200)
                _roots.operands[-1].append(value_3201)
                value_3202 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3202)
                value_3203 = _Cell("productIcon")
                _roots.operands[-1].append(value_3203)
                value_3204 = _Cell(2.0)
                _roots.operands[-1].append(value_3204)
                value_3205 = _Cell("")
                _roots.operands[-1].append(value_3205)
                value_3206 = _Cell(True)
                _roots.operands[-1].append(value_3206)
                value_3207 = _Cell(True)
                _roots.operands[-1].append(value_3207)
                def value_3208():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3208()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3209 = _roots.keep(value_3208())
                value_3210 = _Cell(value_3209)
                _roots.operands[-1].append(value_3210)
                value_3211 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3202, value_3203, value_3204, value_3205, value_3206, value_3207, value_3210)
                _roots.operands[-1].append(value_3211)
                value_3212 = _Cell(value_3211)
                _roots.operands[-1].append(value_3212)
                value_3213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3213)
                value_3214 = _Cell(value_3213)
                _roots.operands[-1].append(value_3214)
                with _roots.heap.scope_context:
                    try:
                        value_3215 = "personalization-outline"
                        value_3216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3215,))
                        value_3217 = _Cell(value_3216)
                        value_3218 = "medium"
                        value_3219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3218,))
                        value_3220 = _Cell(value_3219)
                        value_3221 = _Vector([value_3217, value_3220], 2)
                        local_t2p_l16708_032de38af6_3221 = _roots.bind(_Cell(value_3221))
                    finally:
                        _roots.heap.poll()
                    value_3223 = _roots.keep(local_t2p_l16708_032de38af6_3221)
                    value_3224 = _roots.keep(value_3223)
                value_3225 = _Cell(value_3224)
                _roots.operands[-1].append(value_3225)
                value_3226 = _Cell("productIcon")
                _roots.operands[-1].append(value_3226)
                value_3227 = _Cell(True)
                _roots.operands[-1].append(value_3227)
                value_3228 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3212, value_3214, value_3225, value_3226, value_3227)
                _roots.operands[-1].append(value_3228)
                value_3229 = _Cell(value_3228)
                _roots.operands[-1].append(value_3229)
                value_3230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3201, value_3229)
            with _roots.heap.statement_context:
                value_3231 = state.global_packages_client_ui_primitives_src_icons__789b51b98b.get()
                _roots.operands[-1].append(value_3231)
                value_3232 = _Cell(value_3231)
                _roots.operands[-1].append(value_3232)
                value_3233 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3233)
                value_3234 = _Cell("productIcon")
                _roots.operands[-1].append(value_3234)
                value_3235 = _Cell(2.0)
                _roots.operands[-1].append(value_3235)
                value_3236 = _Cell("")
                _roots.operands[-1].append(value_3236)
                value_3237 = _Cell(True)
                _roots.operands[-1].append(value_3237)
                value_3238 = _Cell(True)
                _roots.operands[-1].append(value_3238)
                def value_3239():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3239()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3240 = _roots.keep(value_3239())
                value_3241 = _Cell(value_3240)
                _roots.operands[-1].append(value_3241)
                value_3242 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3233, value_3234, value_3235, value_3236, value_3237, value_3238, value_3241)
                _roots.operands[-1].append(value_3242)
                value_3243 = _Cell(value_3242)
                _roots.operands[-1].append(value_3243)
                value_3244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3244)
                value_3245 = _Cell(value_3244)
                _roots.operands[-1].append(value_3245)
                with _roots.heap.scope_context:
                    try:
                        value_3246 = "project-add-outline"
                        value_3247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3246,))
                        value_3248 = _Cell(value_3247)
                        value_3249 = "regular"
                        value_3250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3249,))
                        value_3251 = _Cell(value_3250)
                        value_3252 = _Vector([value_3248, value_3251], 2)
                        local_t2p_l16709_4ba3c95be8_3252 = _roots.bind(_Cell(value_3252))
                    finally:
                        _roots.heap.poll()
                    value_3254 = _roots.keep(local_t2p_l16709_4ba3c95be8_3252)
                    value_3255 = _roots.keep(value_3254)
                value_3256 = _Cell(value_3255)
                _roots.operands[-1].append(value_3256)
                value_3257 = _Cell("productIcon")
                _roots.operands[-1].append(value_3257)
                value_3258 = _Cell(True)
                _roots.operands[-1].append(value_3258)
                value_3259 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3243, value_3245, value_3256, value_3257, value_3258)
                _roots.operands[-1].append(value_3259)
                value_3260 = _Cell(value_3259)
                _roots.operands[-1].append(value_3260)
                value_3261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3232, value_3260)
            with _roots.heap.statement_context:
                value_3262 = state.global_packages_client_ui_primitives_src_icons__e969d49082.get()
                _roots.operands[-1].append(value_3262)
                value_3263 = _Cell(value_3262)
                _roots.operands[-1].append(value_3263)
                value_3264 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3264)
                value_3265 = _Cell("productIcon")
                _roots.operands[-1].append(value_3265)
                value_3266 = _Cell(2.0)
                _roots.operands[-1].append(value_3266)
                value_3267 = _Cell("")
                _roots.operands[-1].append(value_3267)
                value_3268 = _Cell(True)
                _roots.operands[-1].append(value_3268)
                value_3269 = _Cell(True)
                _roots.operands[-1].append(value_3269)
                def value_3270():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3270()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3271 = _roots.keep(value_3270())
                value_3272 = _Cell(value_3271)
                _roots.operands[-1].append(value_3272)
                value_3273 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3264, value_3265, value_3266, value_3267, value_3268, value_3269, value_3272)
                _roots.operands[-1].append(value_3273)
                value_3274 = _Cell(value_3273)
                _roots.operands[-1].append(value_3274)
                value_3275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3275)
                value_3276 = _Cell(value_3275)
                _roots.operands[-1].append(value_3276)
                with _roots.heap.scope_context:
                    try:
                        value_3277 = "project-add-outline"
                        value_3278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3277,))
                        value_3279 = _Cell(value_3278)
                        value_3280 = "medium"
                        value_3281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3280,))
                        value_3282 = _Cell(value_3281)
                        value_3283 = _Vector([value_3279, value_3282], 2)
                        local_t2p_l16710_03414be0e5_3283 = _roots.bind(_Cell(value_3283))
                    finally:
                        _roots.heap.poll()
                    value_3285 = _roots.keep(local_t2p_l16710_03414be0e5_3283)
                    value_3286 = _roots.keep(value_3285)
                value_3287 = _Cell(value_3286)
                _roots.operands[-1].append(value_3287)
                value_3288 = _Cell("productIcon")
                _roots.operands[-1].append(value_3288)
                value_3289 = _Cell(True)
                _roots.operands[-1].append(value_3289)
                value_3290 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3274, value_3276, value_3287, value_3288, value_3289)
                _roots.operands[-1].append(value_3290)
                value_3291 = _Cell(value_3290)
                _roots.operands[-1].append(value_3291)
                value_3292 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3263, value_3291)
            with _roots.heap.statement_context:
                value_3293 = state.global_packages_client_ui_primitives_src_icons__1a95cd89c5.get()
                _roots.operands[-1].append(value_3293)
                value_3294 = _Cell(value_3293)
                _roots.operands[-1].append(value_3294)
                value_3295 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3295)
                value_3296 = _Cell("productIcon")
                _roots.operands[-1].append(value_3296)
                value_3297 = _Cell(2.0)
                _roots.operands[-1].append(value_3297)
                value_3298 = _Cell("")
                _roots.operands[-1].append(value_3298)
                value_3299 = _Cell(True)
                _roots.operands[-1].append(value_3299)
                value_3300 = _Cell(True)
                _roots.operands[-1].append(value_3300)
                def value_3301():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3301()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3302 = _roots.keep(value_3301())
                value_3303 = _Cell(value_3302)
                _roots.operands[-1].append(value_3303)
                value_3304 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3295, value_3296, value_3297, value_3298, value_3299, value_3300, value_3303)
                _roots.operands[-1].append(value_3304)
                value_3305 = _Cell(value_3304)
                _roots.operands[-1].append(value_3305)
                value_3306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3306)
                value_3307 = _Cell(value_3306)
                _roots.operands[-1].append(value_3307)
                with _roots.heap.scope_context:
                    try:
                        value_3308 = "folder-open-outline"
                        value_3309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3308,))
                        value_3310 = _Cell(value_3309)
                        value_3311 = "regular"
                        value_3312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3311,))
                        value_3313 = _Cell(value_3312)
                        value_3314 = _Vector([value_3310, value_3313], 2)
                        local_t2p_l16711_bc5a630de7_3314 = _roots.bind(_Cell(value_3314))
                    finally:
                        _roots.heap.poll()
                    value_3316 = _roots.keep(local_t2p_l16711_bc5a630de7_3314)
                    value_3317 = _roots.keep(value_3316)
                value_3318 = _Cell(value_3317)
                _roots.operands[-1].append(value_3318)
                value_3319 = _Cell("productIcon")
                _roots.operands[-1].append(value_3319)
                value_3320 = _Cell(True)
                _roots.operands[-1].append(value_3320)
                value_3321 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3305, value_3307, value_3318, value_3319, value_3320)
                _roots.operands[-1].append(value_3321)
                value_3322 = _Cell(value_3321)
                _roots.operands[-1].append(value_3322)
                value_3323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3294, value_3322)
            with _roots.heap.statement_context:
                value_3324 = state.global_packages_client_ui_primitives_src_icons__e1b1892d5a.get()
                _roots.operands[-1].append(value_3324)
                value_3325 = _Cell(value_3324)
                _roots.operands[-1].append(value_3325)
                value_3326 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3326)
                value_3327 = _Cell("productIcon")
                _roots.operands[-1].append(value_3327)
                value_3328 = _Cell(2.0)
                _roots.operands[-1].append(value_3328)
                value_3329 = _Cell("")
                _roots.operands[-1].append(value_3329)
                value_3330 = _Cell(True)
                _roots.operands[-1].append(value_3330)
                value_3331 = _Cell(True)
                _roots.operands[-1].append(value_3331)
                def value_3332():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3332()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3333 = _roots.keep(value_3332())
                value_3334 = _Cell(value_3333)
                _roots.operands[-1].append(value_3334)
                value_3335 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3326, value_3327, value_3328, value_3329, value_3330, value_3331, value_3334)
                _roots.operands[-1].append(value_3335)
                value_3336 = _Cell(value_3335)
                _roots.operands[-1].append(value_3336)
                value_3337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3337)
                value_3338 = _Cell(value_3337)
                _roots.operands[-1].append(value_3338)
                with _roots.heap.scope_context:
                    try:
                        value_3339 = "folder-open-outline"
                        value_3340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3339,))
                        value_3341 = _Cell(value_3340)
                        value_3342 = "medium"
                        value_3343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3342,))
                        value_3344 = _Cell(value_3343)
                        value_3345 = _Vector([value_3341, value_3344], 2)
                        local_t2p_l16712_e2dc04f6ed_3345 = _roots.bind(_Cell(value_3345))
                    finally:
                        _roots.heap.poll()
                    value_3347 = _roots.keep(local_t2p_l16712_e2dc04f6ed_3345)
                    value_3348 = _roots.keep(value_3347)
                value_3349 = _Cell(value_3348)
                _roots.operands[-1].append(value_3349)
                value_3350 = _Cell("productIcon")
                _roots.operands[-1].append(value_3350)
                value_3351 = _Cell(True)
                _roots.operands[-1].append(value_3351)
                value_3352 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3336, value_3338, value_3349, value_3350, value_3351)
                _roots.operands[-1].append(value_3352)
                value_3353 = _Cell(value_3352)
                _roots.operands[-1].append(value_3353)
                value_3354 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3325, value_3353)
            with _roots.heap.statement_context:
                value_3355 = state.global_packages_client_ui_primitives_src_icons__c889fb8bf5.get()
                _roots.operands[-1].append(value_3355)
                value_3356 = _Cell(value_3355)
                _roots.operands[-1].append(value_3356)
                value_3357 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3357)
                value_3358 = _Cell("productIcon")
                _roots.operands[-1].append(value_3358)
                value_3359 = _Cell(2.0)
                _roots.operands[-1].append(value_3359)
                value_3360 = _Cell("")
                _roots.operands[-1].append(value_3360)
                value_3361 = _Cell(True)
                _roots.operands[-1].append(value_3361)
                value_3362 = _Cell(True)
                _roots.operands[-1].append(value_3362)
                def value_3363():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3363()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3364 = _roots.keep(value_3363())
                value_3365 = _Cell(value_3364)
                _roots.operands[-1].append(value_3365)
                value_3366 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3357, value_3358, value_3359, value_3360, value_3361, value_3362, value_3365)
                _roots.operands[-1].append(value_3366)
                value_3367 = _Cell(value_3366)
                _roots.operands[-1].append(value_3367)
                value_3368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3368)
                value_3369 = _Cell(value_3368)
                _roots.operands[-1].append(value_3369)
                with _roots.heap.scope_context:
                    try:
                        value_3370 = "folder-open"
                        value_3371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3370,))
                        value_3372 = _Cell(value_3371)
                        value_3373 = "regular"
                        value_3374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3373,))
                        value_3375 = _Cell(value_3374)
                        value_3376 = _Vector([value_3372, value_3375], 2)
                        local_t2p_l16713_4166120481_3376 = _roots.bind(_Cell(value_3376))
                    finally:
                        _roots.heap.poll()
                    value_3378 = _roots.keep(local_t2p_l16713_4166120481_3376)
                    value_3379 = _roots.keep(value_3378)
                value_3380 = _Cell(value_3379)
                _roots.operands[-1].append(value_3380)
                value_3381 = _Cell("productIcon")
                _roots.operands[-1].append(value_3381)
                value_3382 = _Cell(True)
                _roots.operands[-1].append(value_3382)
                value_3383 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3367, value_3369, value_3380, value_3381, value_3382)
                _roots.operands[-1].append(value_3383)
                value_3384 = _Cell(value_3383)
                _roots.operands[-1].append(value_3384)
                value_3385 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3356, value_3384)
            with _roots.heap.statement_context:
                value_3386 = state.global_packages_client_ui_primitives_src_icons__a137ce4188.get()
                _roots.operands[-1].append(value_3386)
                value_3387 = _Cell(value_3386)
                _roots.operands[-1].append(value_3387)
                value_3388 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3388)
                value_3389 = _Cell("productIcon")
                _roots.operands[-1].append(value_3389)
                value_3390 = _Cell(2.0)
                _roots.operands[-1].append(value_3390)
                value_3391 = _Cell("")
                _roots.operands[-1].append(value_3391)
                value_3392 = _Cell(True)
                _roots.operands[-1].append(value_3392)
                value_3393 = _Cell(True)
                _roots.operands[-1].append(value_3393)
                def value_3394():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3394()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3395 = _roots.keep(value_3394())
                value_3396 = _Cell(value_3395)
                _roots.operands[-1].append(value_3396)
                value_3397 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3388, value_3389, value_3390, value_3391, value_3392, value_3393, value_3396)
                _roots.operands[-1].append(value_3397)
                value_3398 = _Cell(value_3397)
                _roots.operands[-1].append(value_3398)
                value_3399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3399)
                value_3400 = _Cell(value_3399)
                _roots.operands[-1].append(value_3400)
                with _roots.heap.scope_context:
                    try:
                        value_3401 = "folder-open"
                        value_3402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3401,))
                        value_3403 = _Cell(value_3402)
                        value_3404 = "medium"
                        value_3405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3404,))
                        value_3406 = _Cell(value_3405)
                        value_3407 = _Vector([value_3403, value_3406], 2)
                        local_t2p_l16714_6a89d3de64_3407 = _roots.bind(_Cell(value_3407))
                    finally:
                        _roots.heap.poll()
                    value_3409 = _roots.keep(local_t2p_l16714_6a89d3de64_3407)
                    value_3410 = _roots.keep(value_3409)
                value_3411 = _Cell(value_3410)
                _roots.operands[-1].append(value_3411)
                value_3412 = _Cell("productIcon")
                _roots.operands[-1].append(value_3412)
                value_3413 = _Cell(True)
                _roots.operands[-1].append(value_3413)
                value_3414 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3398, value_3400, value_3411, value_3412, value_3413)
                _roots.operands[-1].append(value_3414)
                value_3415 = _Cell(value_3414)
                _roots.operands[-1].append(value_3415)
                value_3416 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3387, value_3415)
            with _roots.heap.statement_context:
                value_3417 = state.global_packages_client_ui_primitives_src_icons__961c48cf21.get()
                _roots.operands[-1].append(value_3417)
                value_3418 = _Cell(value_3417)
                _roots.operands[-1].append(value_3418)
                value_3419 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3419)
                value_3420 = _Cell("productIcon")
                _roots.operands[-1].append(value_3420)
                value_3421 = _Cell(2.0)
                _roots.operands[-1].append(value_3421)
                value_3422 = _Cell("")
                _roots.operands[-1].append(value_3422)
                value_3423 = _Cell(True)
                _roots.operands[-1].append(value_3423)
                value_3424 = _Cell(True)
                _roots.operands[-1].append(value_3424)
                def value_3425():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3425()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3426 = _roots.keep(value_3425())
                value_3427 = _Cell(value_3426)
                _roots.operands[-1].append(value_3427)
                value_3428 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3419, value_3420, value_3421, value_3422, value_3423, value_3424, value_3427)
                _roots.operands[-1].append(value_3428)
                value_3429 = _Cell(value_3428)
                _roots.operands[-1].append(value_3429)
                value_3430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3430)
                value_3431 = _Cell(value_3430)
                _roots.operands[-1].append(value_3431)
                with _roots.heap.scope_context:
                    try:
                        value_3432 = "folder-close"
                        value_3433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3432,))
                        value_3434 = _Cell(value_3433)
                        value_3435 = "regular"
                        value_3436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3435,))
                        value_3437 = _Cell(value_3436)
                        value_3438 = _Vector([value_3434, value_3437], 2)
                        local_t2p_l16715_5fb9ee8e96_3438 = _roots.bind(_Cell(value_3438))
                    finally:
                        _roots.heap.poll()
                    value_3440 = _roots.keep(local_t2p_l16715_5fb9ee8e96_3438)
                    value_3441 = _roots.keep(value_3440)
                value_3442 = _Cell(value_3441)
                _roots.operands[-1].append(value_3442)
                value_3443 = _Cell("productIcon")
                _roots.operands[-1].append(value_3443)
                value_3444 = _Cell(True)
                _roots.operands[-1].append(value_3444)
                value_3445 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3429, value_3431, value_3442, value_3443, value_3444)
                _roots.operands[-1].append(value_3445)
                value_3446 = _Cell(value_3445)
                _roots.operands[-1].append(value_3446)
                value_3447 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3418, value_3446)
            with _roots.heap.statement_context:
                value_3448 = state.global_packages_client_ui_primitives_src_icons__f69a49e1ec.get()
                _roots.operands[-1].append(value_3448)
                value_3449 = _Cell(value_3448)
                _roots.operands[-1].append(value_3449)
                value_3450 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3450)
                value_3451 = _Cell("productIcon")
                _roots.operands[-1].append(value_3451)
                value_3452 = _Cell(2.0)
                _roots.operands[-1].append(value_3452)
                value_3453 = _Cell("")
                _roots.operands[-1].append(value_3453)
                value_3454 = _Cell(True)
                _roots.operands[-1].append(value_3454)
                value_3455 = _Cell(True)
                _roots.operands[-1].append(value_3455)
                def value_3456():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3456()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3457 = _roots.keep(value_3456())
                value_3458 = _Cell(value_3457)
                _roots.operands[-1].append(value_3458)
                value_3459 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3450, value_3451, value_3452, value_3453, value_3454, value_3455, value_3458)
                _roots.operands[-1].append(value_3459)
                value_3460 = _Cell(value_3459)
                _roots.operands[-1].append(value_3460)
                value_3461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3461)
                value_3462 = _Cell(value_3461)
                _roots.operands[-1].append(value_3462)
                with _roots.heap.scope_context:
                    try:
                        value_3463 = "folder-close"
                        value_3464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3463,))
                        value_3465 = _Cell(value_3464)
                        value_3466 = "medium"
                        value_3467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3466,))
                        value_3468 = _Cell(value_3467)
                        value_3469 = _Vector([value_3465, value_3468], 2)
                        local_t2p_l16716_99b7a650b2_3469 = _roots.bind(_Cell(value_3469))
                    finally:
                        _roots.heap.poll()
                    value_3471 = _roots.keep(local_t2p_l16716_99b7a650b2_3469)
                    value_3472 = _roots.keep(value_3471)
                value_3473 = _Cell(value_3472)
                _roots.operands[-1].append(value_3473)
                value_3474 = _Cell("productIcon")
                _roots.operands[-1].append(value_3474)
                value_3475 = _Cell(True)
                _roots.operands[-1].append(value_3475)
                value_3476 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3460, value_3462, value_3473, value_3474, value_3475)
                _roots.operands[-1].append(value_3476)
                value_3477 = _Cell(value_3476)
                _roots.operands[-1].append(value_3477)
                value_3478 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3449, value_3477)
            with _roots.heap.statement_context:
                value_3479 = state.global_packages_client_ui_primitives_src_icons__398b7db74c.get()
                _roots.operands[-1].append(value_3479)
                value_3480 = _Cell(value_3479)
                _roots.operands[-1].append(value_3480)
                value_3481 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3481)
                value_3482 = _Cell("productIcon")
                _roots.operands[-1].append(value_3482)
                value_3483 = _Cell(2.0)
                _roots.operands[-1].append(value_3483)
                value_3484 = _Cell("")
                _roots.operands[-1].append(value_3484)
                value_3485 = _Cell(True)
                _roots.operands[-1].append(value_3485)
                value_3486 = _Cell(True)
                _roots.operands[-1].append(value_3486)
                def value_3487():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3487()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3488 = _roots.keep(value_3487())
                value_3489 = _Cell(value_3488)
                _roots.operands[-1].append(value_3489)
                value_3490 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3481, value_3482, value_3483, value_3484, value_3485, value_3486, value_3489)
                _roots.operands[-1].append(value_3490)
                value_3491 = _Cell(value_3490)
                _roots.operands[-1].append(value_3491)
                value_3492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3492)
                value_3493 = _Cell(value_3492)
                _roots.operands[-1].append(value_3493)
                with _roots.heap.scope_context:
                    try:
                        value_3494 = "tree-corner"
                        value_3495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3494,))
                        value_3496 = _Cell(value_3495)
                        value_3497 = "regular"
                        value_3498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3497,))
                        value_3499 = _Cell(value_3498)
                        value_3500 = _Vector([value_3496, value_3499], 2)
                        local_t2p_l16717_d26342833a_3500 = _roots.bind(_Cell(value_3500))
                    finally:
                        _roots.heap.poll()
                    value_3502 = _roots.keep(local_t2p_l16717_d26342833a_3500)
                    value_3503 = _roots.keep(value_3502)
                value_3504 = _Cell(value_3503)
                _roots.operands[-1].append(value_3504)
                value_3505 = _Cell("productIcon")
                _roots.operands[-1].append(value_3505)
                value_3506 = _Cell(True)
                _roots.operands[-1].append(value_3506)
                value_3507 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3491, value_3493, value_3504, value_3505, value_3506)
                _roots.operands[-1].append(value_3507)
                value_3508 = _Cell(value_3507)
                _roots.operands[-1].append(value_3508)
                value_3509 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3480, value_3508)
            with _roots.heap.statement_context:
                value_3510 = state.global_packages_client_ui_primitives_src_icons__4dc7242755.get()
                _roots.operands[-1].append(value_3510)
                value_3511 = _Cell(value_3510)
                _roots.operands[-1].append(value_3511)
                value_3512 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3512)
                value_3513 = _Cell("productIcon")
                _roots.operands[-1].append(value_3513)
                value_3514 = _Cell(2.0)
                _roots.operands[-1].append(value_3514)
                value_3515 = _Cell("")
                _roots.operands[-1].append(value_3515)
                value_3516 = _Cell(True)
                _roots.operands[-1].append(value_3516)
                value_3517 = _Cell(True)
                _roots.operands[-1].append(value_3517)
                def value_3518():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3518()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3519 = _roots.keep(value_3518())
                value_3520 = _Cell(value_3519)
                _roots.operands[-1].append(value_3520)
                value_3521 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3512, value_3513, value_3514, value_3515, value_3516, value_3517, value_3520)
                _roots.operands[-1].append(value_3521)
                value_3522 = _Cell(value_3521)
                _roots.operands[-1].append(value_3522)
                value_3523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3523)
                value_3524 = _Cell(value_3523)
                _roots.operands[-1].append(value_3524)
                with _roots.heap.scope_context:
                    try:
                        value_3525 = "tree-corner"
                        value_3526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3525,))
                        value_3527 = _Cell(value_3526)
                        value_3528 = "medium"
                        value_3529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3528,))
                        value_3530 = _Cell(value_3529)
                        value_3531 = _Vector([value_3527, value_3530], 2)
                        local_t2p_l16718_360de8a721_3531 = _roots.bind(_Cell(value_3531))
                    finally:
                        _roots.heap.poll()
                    value_3533 = _roots.keep(local_t2p_l16718_360de8a721_3531)
                    value_3534 = _roots.keep(value_3533)
                value_3535 = _Cell(value_3534)
                _roots.operands[-1].append(value_3535)
                value_3536 = _Cell("productIcon")
                _roots.operands[-1].append(value_3536)
                value_3537 = _Cell(True)
                _roots.operands[-1].append(value_3537)
                value_3538 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3522, value_3524, value_3535, value_3536, value_3537)
                _roots.operands[-1].append(value_3538)
                value_3539 = _Cell(value_3538)
                _roots.operands[-1].append(value_3539)
                value_3540 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3511, value_3539)
            with _roots.heap.statement_context:
                value_3541 = state.global_packages_client_ui_primitives_src_icons__c470b2063b.get()
                _roots.operands[-1].append(value_3541)
                value_3542 = _Cell(value_3541)
                _roots.operands[-1].append(value_3542)
                value_3543 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3543)
                value_3544 = _Cell("productIcon")
                _roots.operands[-1].append(value_3544)
                value_3545 = _Cell(2.0)
                _roots.operands[-1].append(value_3545)
                value_3546 = _Cell("")
                _roots.operands[-1].append(value_3546)
                value_3547 = _Cell(True)
                _roots.operands[-1].append(value_3547)
                value_3548 = _Cell(True)
                _roots.operands[-1].append(value_3548)
                def value_3549():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3549()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3550 = _roots.keep(value_3549())
                value_3551 = _Cell(value_3550)
                _roots.operands[-1].append(value_3551)
                value_3552 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3543, value_3544, value_3545, value_3546, value_3547, value_3548, value_3551)
                _roots.operands[-1].append(value_3552)
                value_3553 = _Cell(value_3552)
                _roots.operands[-1].append(value_3553)
                value_3554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3554)
                value_3555 = _Cell(value_3554)
                _roots.operands[-1].append(value_3555)
                with _roots.heap.scope_context:
                    try:
                        value_3556 = "light-outline"
                        value_3557 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3556,))
                        value_3558 = _Cell(value_3557)
                        value_3559 = "regular"
                        value_3560 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3559,))
                        value_3561 = _Cell(value_3560)
                        value_3562 = _Vector([value_3558, value_3561], 2)
                        local_t2p_l16719_28b1559b00_3562 = _roots.bind(_Cell(value_3562))
                    finally:
                        _roots.heap.poll()
                    value_3564 = _roots.keep(local_t2p_l16719_28b1559b00_3562)
                    value_3565 = _roots.keep(value_3564)
                value_3566 = _Cell(value_3565)
                _roots.operands[-1].append(value_3566)
                value_3567 = _Cell("productIcon")
                _roots.operands[-1].append(value_3567)
                value_3568 = _Cell(True)
                _roots.operands[-1].append(value_3568)
                value_3569 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3553, value_3555, value_3566, value_3567, value_3568)
                _roots.operands[-1].append(value_3569)
                value_3570 = _Cell(value_3569)
                _roots.operands[-1].append(value_3570)
                value_3571 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3542, value_3570)
            with _roots.heap.statement_context:
                value_3572 = state.global_packages_client_ui_primitives_src_icons__0aac409748.get()
                _roots.operands[-1].append(value_3572)
                value_3573 = _Cell(value_3572)
                _roots.operands[-1].append(value_3573)
                value_3574 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3574)
                value_3575 = _Cell("productIcon")
                _roots.operands[-1].append(value_3575)
                value_3576 = _Cell(2.0)
                _roots.operands[-1].append(value_3576)
                value_3577 = _Cell("")
                _roots.operands[-1].append(value_3577)
                value_3578 = _Cell(True)
                _roots.operands[-1].append(value_3578)
                value_3579 = _Cell(True)
                _roots.operands[-1].append(value_3579)
                def value_3580():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3580()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3581 = _roots.keep(value_3580())
                value_3582 = _Cell(value_3581)
                _roots.operands[-1].append(value_3582)
                value_3583 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3574, value_3575, value_3576, value_3577, value_3578, value_3579, value_3582)
                _roots.operands[-1].append(value_3583)
                value_3584 = _Cell(value_3583)
                _roots.operands[-1].append(value_3584)
                value_3585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3585)
                value_3586 = _Cell(value_3585)
                _roots.operands[-1].append(value_3586)
                with _roots.heap.scope_context:
                    try:
                        value_3587 = "light-outline"
                        value_3588 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3587,))
                        value_3589 = _Cell(value_3588)
                        value_3590 = "medium"
                        value_3591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3590,))
                        value_3592 = _Cell(value_3591)
                        value_3593 = _Vector([value_3589, value_3592], 2)
                        local_t2p_l16720_d735780299_3593 = _roots.bind(_Cell(value_3593))
                    finally:
                        _roots.heap.poll()
                    value_3595 = _roots.keep(local_t2p_l16720_d735780299_3593)
                    value_3596 = _roots.keep(value_3595)
                value_3597 = _Cell(value_3596)
                _roots.operands[-1].append(value_3597)
                value_3598 = _Cell("productIcon")
                _roots.operands[-1].append(value_3598)
                value_3599 = _Cell(True)
                _roots.operands[-1].append(value_3599)
                value_3600 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3584, value_3586, value_3597, value_3598, value_3599)
                _roots.operands[-1].append(value_3600)
                value_3601 = _Cell(value_3600)
                _roots.operands[-1].append(value_3601)
                value_3602 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3573, value_3601)
            with _roots.heap.statement_context:
                value_3603 = state.global_packages_client_ui_primitives_src_icons__b17f0dc586.get()
                _roots.operands[-1].append(value_3603)
                value_3604 = _Cell(value_3603)
                _roots.operands[-1].append(value_3604)
                value_3605 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3605)
                value_3606 = _Cell("productIcon")
                _roots.operands[-1].append(value_3606)
                value_3607 = _Cell(2.0)
                _roots.operands[-1].append(value_3607)
                value_3608 = _Cell("")
                _roots.operands[-1].append(value_3608)
                value_3609 = _Cell(True)
                _roots.operands[-1].append(value_3609)
                value_3610 = _Cell(True)
                _roots.operands[-1].append(value_3610)
                def value_3611():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3611()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3612 = _roots.keep(value_3611())
                value_3613 = _Cell(value_3612)
                _roots.operands[-1].append(value_3613)
                value_3614 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3605, value_3606, value_3607, value_3608, value_3609, value_3610, value_3613)
                _roots.operands[-1].append(value_3614)
                value_3615 = _Cell(value_3614)
                _roots.operands[-1].append(value_3615)
                value_3616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3616)
                value_3617 = _Cell(value_3616)
                _roots.operands[-1].append(value_3617)
                with _roots.heap.scope_context:
                    try:
                        value_3618 = "dark-outline"
                        value_3619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3618,))
                        value_3620 = _Cell(value_3619)
                        value_3621 = "regular"
                        value_3622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3621,))
                        value_3623 = _Cell(value_3622)
                        value_3624 = _Vector([value_3620, value_3623], 2)
                        local_t2p_l16721_6d1b75eadb_3624 = _roots.bind(_Cell(value_3624))
                    finally:
                        _roots.heap.poll()
                    value_3626 = _roots.keep(local_t2p_l16721_6d1b75eadb_3624)
                    value_3627 = _roots.keep(value_3626)
                value_3628 = _Cell(value_3627)
                _roots.operands[-1].append(value_3628)
                value_3629 = _Cell("productIcon")
                _roots.operands[-1].append(value_3629)
                value_3630 = _Cell(True)
                _roots.operands[-1].append(value_3630)
                value_3631 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3615, value_3617, value_3628, value_3629, value_3630)
                _roots.operands[-1].append(value_3631)
                value_3632 = _Cell(value_3631)
                _roots.operands[-1].append(value_3632)
                value_3633 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3604, value_3632)
            with _roots.heap.statement_context:
                value_3634 = state.global_packages_client_ui_primitives_src_icons__cfa15e0b3a.get()
                _roots.operands[-1].append(value_3634)
                value_3635 = _Cell(value_3634)
                _roots.operands[-1].append(value_3635)
                value_3636 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3636)
                value_3637 = _Cell("productIcon")
                _roots.operands[-1].append(value_3637)
                value_3638 = _Cell(2.0)
                _roots.operands[-1].append(value_3638)
                value_3639 = _Cell("")
                _roots.operands[-1].append(value_3639)
                value_3640 = _Cell(True)
                _roots.operands[-1].append(value_3640)
                value_3641 = _Cell(True)
                _roots.operands[-1].append(value_3641)
                def value_3642():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3642()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3643 = _roots.keep(value_3642())
                value_3644 = _Cell(value_3643)
                _roots.operands[-1].append(value_3644)
                value_3645 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3636, value_3637, value_3638, value_3639, value_3640, value_3641, value_3644)
                _roots.operands[-1].append(value_3645)
                value_3646 = _Cell(value_3645)
                _roots.operands[-1].append(value_3646)
                value_3647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3647)
                value_3648 = _Cell(value_3647)
                _roots.operands[-1].append(value_3648)
                with _roots.heap.scope_context:
                    try:
                        value_3649 = "dark-outline"
                        value_3650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3649,))
                        value_3651 = _Cell(value_3650)
                        value_3652 = "medium"
                        value_3653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3652,))
                        value_3654 = _Cell(value_3653)
                        value_3655 = _Vector([value_3651, value_3654], 2)
                        local_t2p_l16722_b4f3670f9f_3655 = _roots.bind(_Cell(value_3655))
                    finally:
                        _roots.heap.poll()
                    value_3657 = _roots.keep(local_t2p_l16722_b4f3670f9f_3655)
                    value_3658 = _roots.keep(value_3657)
                value_3659 = _Cell(value_3658)
                _roots.operands[-1].append(value_3659)
                value_3660 = _Cell("productIcon")
                _roots.operands[-1].append(value_3660)
                value_3661 = _Cell(True)
                _roots.operands[-1].append(value_3661)
                value_3662 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3646, value_3648, value_3659, value_3660, value_3661)
                _roots.operands[-1].append(value_3662)
                value_3663 = _Cell(value_3662)
                _roots.operands[-1].append(value_3663)
                value_3664 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3635, value_3663)
            with _roots.heap.statement_context:
                value_3665 = state.global_packages_client_ui_primitives_src_icons__a6e35b2542.get()
                _roots.operands[-1].append(value_3665)
                value_3666 = _Cell(value_3665)
                _roots.operands[-1].append(value_3666)
                value_3667 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3667)
                value_3668 = _Cell("productIcon")
                _roots.operands[-1].append(value_3668)
                value_3669 = _Cell(2.0)
                _roots.operands[-1].append(value_3669)
                value_3670 = _Cell("")
                _roots.operands[-1].append(value_3670)
                value_3671 = _Cell(True)
                _roots.operands[-1].append(value_3671)
                value_3672 = _Cell(True)
                _roots.operands[-1].append(value_3672)
                def value_3673():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3673()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3674 = _roots.keep(value_3673())
                value_3675 = _Cell(value_3674)
                _roots.operands[-1].append(value_3675)
                value_3676 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3667, value_3668, value_3669, value_3670, value_3671, value_3672, value_3675)
                _roots.operands[-1].append(value_3676)
                value_3677 = _Cell(value_3676)
                _roots.operands[-1].append(value_3677)
                value_3678 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3678)
                value_3679 = _Cell(value_3678)
                _roots.operands[-1].append(value_3679)
                with _roots.heap.scope_context:
                    try:
                        value_3680 = "followsystem-outline"
                        value_3681 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3680,))
                        value_3682 = _Cell(value_3681)
                        value_3683 = "regular"
                        value_3684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3683,))
                        value_3685 = _Cell(value_3684)
                        value_3686 = _Vector([value_3682, value_3685], 2)
                        local_t2p_l16723_e263d6aa48_3686 = _roots.bind(_Cell(value_3686))
                    finally:
                        _roots.heap.poll()
                    value_3688 = _roots.keep(local_t2p_l16723_e263d6aa48_3686)
                    value_3689 = _roots.keep(value_3688)
                value_3690 = _Cell(value_3689)
                _roots.operands[-1].append(value_3690)
                value_3691 = _Cell("productIcon")
                _roots.operands[-1].append(value_3691)
                value_3692 = _Cell(True)
                _roots.operands[-1].append(value_3692)
                value_3693 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3677, value_3679, value_3690, value_3691, value_3692)
                _roots.operands[-1].append(value_3693)
                value_3694 = _Cell(value_3693)
                _roots.operands[-1].append(value_3694)
                value_3695 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3666, value_3694)
            with _roots.heap.statement_context:
                value_3696 = state.global_packages_client_ui_primitives_src_icons__4c7bf99162.get()
                _roots.operands[-1].append(value_3696)
                value_3697 = _Cell(value_3696)
                _roots.operands[-1].append(value_3697)
                value_3698 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3698)
                value_3699 = _Cell("productIcon")
                _roots.operands[-1].append(value_3699)
                value_3700 = _Cell(2.0)
                _roots.operands[-1].append(value_3700)
                value_3701 = _Cell("")
                _roots.operands[-1].append(value_3701)
                value_3702 = _Cell(True)
                _roots.operands[-1].append(value_3702)
                value_3703 = _Cell(True)
                _roots.operands[-1].append(value_3703)
                def value_3704():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3704()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3705 = _roots.keep(value_3704())
                value_3706 = _Cell(value_3705)
                _roots.operands[-1].append(value_3706)
                value_3707 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3698, value_3699, value_3700, value_3701, value_3702, value_3703, value_3706)
                _roots.operands[-1].append(value_3707)
                value_3708 = _Cell(value_3707)
                _roots.operands[-1].append(value_3708)
                value_3709 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3709)
                value_3710 = _Cell(value_3709)
                _roots.operands[-1].append(value_3710)
                with _roots.heap.scope_context:
                    try:
                        value_3711 = "followsystem-outline"
                        value_3712 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3711,))
                        value_3713 = _Cell(value_3712)
                        value_3714 = "medium"
                        value_3715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3714,))
                        value_3716 = _Cell(value_3715)
                        value_3717 = _Vector([value_3713, value_3716], 2)
                        local_t2p_l16724_4332bbb279_3717 = _roots.bind(_Cell(value_3717))
                    finally:
                        _roots.heap.poll()
                    value_3719 = _roots.keep(local_t2p_l16724_4332bbb279_3717)
                    value_3720 = _roots.keep(value_3719)
                value_3721 = _Cell(value_3720)
                _roots.operands[-1].append(value_3721)
                value_3722 = _Cell("productIcon")
                _roots.operands[-1].append(value_3722)
                value_3723 = _Cell(True)
                _roots.operands[-1].append(value_3723)
                value_3724 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3708, value_3710, value_3721, value_3722, value_3723)
                _roots.operands[-1].append(value_3724)
                value_3725 = _Cell(value_3724)
                _roots.operands[-1].append(value_3725)
                value_3726 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3697, value_3725)
            with _roots.heap.statement_context:
                value_3727 = state.global_packages_client_ui_primitives_src_icons__c1c7a7e72c.get()
                _roots.operands[-1].append(value_3727)
                value_3728 = _Cell(value_3727)
                _roots.operands[-1].append(value_3728)
                value_3729 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3729)
                value_3730 = _Cell("productIcon")
                _roots.operands[-1].append(value_3730)
                value_3731 = _Cell(2.0)
                _roots.operands[-1].append(value_3731)
                value_3732 = _Cell("")
                _roots.operands[-1].append(value_3732)
                value_3733 = _Cell(True)
                _roots.operands[-1].append(value_3733)
                value_3734 = _Cell(True)
                _roots.operands[-1].append(value_3734)
                def value_3735():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3735()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3736 = _roots.keep(value_3735())
                value_3737 = _Cell(value_3736)
                _roots.operands[-1].append(value_3737)
                value_3738 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3729, value_3730, value_3731, value_3732, value_3733, value_3734, value_3737)
                _roots.operands[-1].append(value_3738)
                value_3739 = _Cell(value_3738)
                _roots.operands[-1].append(value_3739)
                value_3740 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3740)
                value_3741 = _Cell(value_3740)
                _roots.operands[-1].append(value_3741)
                with _roots.heap.scope_context:
                    try:
                        value_3742 = "data-outline"
                        value_3743 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3742,))
                        value_3744 = _Cell(value_3743)
                        value_3745 = "regular"
                        value_3746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3745,))
                        value_3747 = _Cell(value_3746)
                        value_3748 = _Vector([value_3744, value_3747], 2)
                        local_t2p_l16725_04ea5515fd_3748 = _roots.bind(_Cell(value_3748))
                    finally:
                        _roots.heap.poll()
                    value_3750 = _roots.keep(local_t2p_l16725_04ea5515fd_3748)
                    value_3751 = _roots.keep(value_3750)
                value_3752 = _Cell(value_3751)
                _roots.operands[-1].append(value_3752)
                value_3753 = _Cell("productIcon")
                _roots.operands[-1].append(value_3753)
                value_3754 = _Cell(True)
                _roots.operands[-1].append(value_3754)
                value_3755 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3739, value_3741, value_3752, value_3753, value_3754)
                _roots.operands[-1].append(value_3755)
                value_3756 = _Cell(value_3755)
                _roots.operands[-1].append(value_3756)
                value_3757 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3728, value_3756)
            with _roots.heap.statement_context:
                value_3758 = state.global_packages_client_ui_primitives_src_icons__80731718fe.get()
                _roots.operands[-1].append(value_3758)
                value_3759 = _Cell(value_3758)
                _roots.operands[-1].append(value_3759)
                value_3760 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3760)
                value_3761 = _Cell("productIcon")
                _roots.operands[-1].append(value_3761)
                value_3762 = _Cell(2.0)
                _roots.operands[-1].append(value_3762)
                value_3763 = _Cell("")
                _roots.operands[-1].append(value_3763)
                value_3764 = _Cell(True)
                _roots.operands[-1].append(value_3764)
                value_3765 = _Cell(True)
                _roots.operands[-1].append(value_3765)
                def value_3766():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3766()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3767 = _roots.keep(value_3766())
                value_3768 = _Cell(value_3767)
                _roots.operands[-1].append(value_3768)
                value_3769 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3760, value_3761, value_3762, value_3763, value_3764, value_3765, value_3768)
                _roots.operands[-1].append(value_3769)
                value_3770 = _Cell(value_3769)
                _roots.operands[-1].append(value_3770)
                value_3771 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3771)
                value_3772 = _Cell(value_3771)
                _roots.operands[-1].append(value_3772)
                with _roots.heap.scope_context:
                    try:
                        value_3773 = "data-outline"
                        value_3774 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3773,))
                        value_3775 = _Cell(value_3774)
                        value_3776 = "medium"
                        value_3777 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3776,))
                        value_3778 = _Cell(value_3777)
                        value_3779 = _Vector([value_3775, value_3778], 2)
                        local_t2p_l16726_a17340c662_3779 = _roots.bind(_Cell(value_3779))
                    finally:
                        _roots.heap.poll()
                    value_3781 = _roots.keep(local_t2p_l16726_a17340c662_3779)
                    value_3782 = _roots.keep(value_3781)
                value_3783 = _Cell(value_3782)
                _roots.operands[-1].append(value_3783)
                value_3784 = _Cell("productIcon")
                _roots.operands[-1].append(value_3784)
                value_3785 = _Cell(True)
                _roots.operands[-1].append(value_3785)
                value_3786 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3770, value_3772, value_3783, value_3784, value_3785)
                _roots.operands[-1].append(value_3786)
                value_3787 = _Cell(value_3786)
                _roots.operands[-1].append(value_3787)
                value_3788 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3759, value_3787)
            with _roots.heap.statement_context:
                value_3789 = state.global_packages_client_ui_primitives_src_icons__76de92ffa5.get()
                _roots.operands[-1].append(value_3789)
                value_3790 = _Cell(value_3789)
                _roots.operands[-1].append(value_3790)
                value_3791 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3791)
                value_3792 = _Cell("productIcon")
                _roots.operands[-1].append(value_3792)
                value_3793 = _Cell(2.0)
                _roots.operands[-1].append(value_3793)
                value_3794 = _Cell("")
                _roots.operands[-1].append(value_3794)
                value_3795 = _Cell(True)
                _roots.operands[-1].append(value_3795)
                value_3796 = _Cell(True)
                _roots.operands[-1].append(value_3796)
                def value_3797():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3797()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3798 = _roots.keep(value_3797())
                value_3799 = _Cell(value_3798)
                _roots.operands[-1].append(value_3799)
                value_3800 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3791, value_3792, value_3793, value_3794, value_3795, value_3796, value_3799)
                _roots.operands[-1].append(value_3800)
                value_3801 = _Cell(value_3800)
                _roots.operands[-1].append(value_3801)
                value_3802 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3802)
                value_3803 = _Cell(value_3802)
                _roots.operands[-1].append(value_3803)
                with _roots.heap.scope_context:
                    try:
                        value_3804 = "database-outline"
                        value_3805 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3804,))
                        value_3806 = _Cell(value_3805)
                        value_3807 = "regular"
                        value_3808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3807,))
                        value_3809 = _Cell(value_3808)
                        value_3810 = _Vector([value_3806, value_3809], 2)
                        local_t2p_l16727_f87f9bfab2_3810 = _roots.bind(_Cell(value_3810))
                    finally:
                        _roots.heap.poll()
                    value_3812 = _roots.keep(local_t2p_l16727_f87f9bfab2_3810)
                    value_3813 = _roots.keep(value_3812)
                value_3814 = _Cell(value_3813)
                _roots.operands[-1].append(value_3814)
                value_3815 = _Cell("productIcon")
                _roots.operands[-1].append(value_3815)
                value_3816 = _Cell(True)
                _roots.operands[-1].append(value_3816)
                value_3817 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3801, value_3803, value_3814, value_3815, value_3816)
                _roots.operands[-1].append(value_3817)
                value_3818 = _Cell(value_3817)
                _roots.operands[-1].append(value_3818)
                value_3819 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3790, value_3818)
            with _roots.heap.statement_context:
                value_3820 = state.global_packages_client_ui_primitives_src_icons__f8ef4021af.get()
                _roots.operands[-1].append(value_3820)
                value_3821 = _Cell(value_3820)
                _roots.operands[-1].append(value_3821)
                value_3822 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3822)
                value_3823 = _Cell("productIcon")
                _roots.operands[-1].append(value_3823)
                value_3824 = _Cell(2.0)
                _roots.operands[-1].append(value_3824)
                value_3825 = _Cell("")
                _roots.operands[-1].append(value_3825)
                value_3826 = _Cell(True)
                _roots.operands[-1].append(value_3826)
                value_3827 = _Cell(True)
                _roots.operands[-1].append(value_3827)
                def value_3828():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3828()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3829 = _roots.keep(value_3828())
                value_3830 = _Cell(value_3829)
                _roots.operands[-1].append(value_3830)
                value_3831 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3822, value_3823, value_3824, value_3825, value_3826, value_3827, value_3830)
                _roots.operands[-1].append(value_3831)
                value_3832 = _Cell(value_3831)
                _roots.operands[-1].append(value_3832)
                value_3833 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3833)
                value_3834 = _Cell(value_3833)
                _roots.operands[-1].append(value_3834)
                with _roots.heap.scope_context:
                    try:
                        value_3835 = "database-outline"
                        value_3836 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3835,))
                        value_3837 = _Cell(value_3836)
                        value_3838 = "medium"
                        value_3839 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3838,))
                        value_3840 = _Cell(value_3839)
                        value_3841 = _Vector([value_3837, value_3840], 2)
                        local_t2p_l16728_4970bb59ca_3841 = _roots.bind(_Cell(value_3841))
                    finally:
                        _roots.heap.poll()
                    value_3843 = _roots.keep(local_t2p_l16728_4970bb59ca_3841)
                    value_3844 = _roots.keep(value_3843)
                value_3845 = _Cell(value_3844)
                _roots.operands[-1].append(value_3845)
                value_3846 = _Cell("productIcon")
                _roots.operands[-1].append(value_3846)
                value_3847 = _Cell(True)
                _roots.operands[-1].append(value_3847)
                value_3848 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3832, value_3834, value_3845, value_3846, value_3847)
                _roots.operands[-1].append(value_3848)
                value_3849 = _Cell(value_3848)
                _roots.operands[-1].append(value_3849)
                value_3850 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3821, value_3849)
            with _roots.heap.statement_context:
                value_3851 = state.global_packages_client_ui_primitives_src_icons__079d646ac8.get()
                _roots.operands[-1].append(value_3851)
                value_3852 = _Cell(value_3851)
                _roots.operands[-1].append(value_3852)
                value_3853 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3853)
                value_3854 = _Cell("productIcon")
                _roots.operands[-1].append(value_3854)
                value_3855 = _Cell(2.0)
                _roots.operands[-1].append(value_3855)
                value_3856 = _Cell("")
                _roots.operands[-1].append(value_3856)
                value_3857 = _Cell(True)
                _roots.operands[-1].append(value_3857)
                value_3858 = _Cell(True)
                _roots.operands[-1].append(value_3858)
                def value_3859():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3859()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3860 = _roots.keep(value_3859())
                value_3861 = _Cell(value_3860)
                _roots.operands[-1].append(value_3861)
                value_3862 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3853, value_3854, value_3855, value_3856, value_3857, value_3858, value_3861)
                _roots.operands[-1].append(value_3862)
                value_3863 = _Cell(value_3862)
                _roots.operands[-1].append(value_3863)
                value_3864 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3864)
                value_3865 = _Cell(value_3864)
                _roots.operands[-1].append(value_3865)
                with _roots.heap.scope_context:
                    try:
                        value_3866 = "clock-outline"
                        value_3867 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3866,))
                        value_3868 = _Cell(value_3867)
                        value_3869 = "regular"
                        value_3870 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3869,))
                        value_3871 = _Cell(value_3870)
                        value_3872 = _Vector([value_3868, value_3871], 2)
                        local_t2p_l16729_aea7493a1f_3872 = _roots.bind(_Cell(value_3872))
                    finally:
                        _roots.heap.poll()
                    value_3874 = _roots.keep(local_t2p_l16729_aea7493a1f_3872)
                    value_3875 = _roots.keep(value_3874)
                value_3876 = _Cell(value_3875)
                _roots.operands[-1].append(value_3876)
                value_3877 = _Cell("productIcon")
                _roots.operands[-1].append(value_3877)
                value_3878 = _Cell(True)
                _roots.operands[-1].append(value_3878)
                value_3879 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3863, value_3865, value_3876, value_3877, value_3878)
                _roots.operands[-1].append(value_3879)
                value_3880 = _Cell(value_3879)
                _roots.operands[-1].append(value_3880)
                value_3881 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3852, value_3880)
            with _roots.heap.statement_context:
                value_3882 = state.global_packages_client_ui_primitives_src_icons__0c0423e745.get()
                _roots.operands[-1].append(value_3882)
                value_3883 = _Cell(value_3882)
                _roots.operands[-1].append(value_3883)
                value_3884 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3884)
                value_3885 = _Cell("productIcon")
                _roots.operands[-1].append(value_3885)
                value_3886 = _Cell(2.0)
                _roots.operands[-1].append(value_3886)
                value_3887 = _Cell("")
                _roots.operands[-1].append(value_3887)
                value_3888 = _Cell(True)
                _roots.operands[-1].append(value_3888)
                value_3889 = _Cell(True)
                _roots.operands[-1].append(value_3889)
                def value_3890():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3890()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3891 = _roots.keep(value_3890())
                value_3892 = _Cell(value_3891)
                _roots.operands[-1].append(value_3892)
                value_3893 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3884, value_3885, value_3886, value_3887, value_3888, value_3889, value_3892)
                _roots.operands[-1].append(value_3893)
                value_3894 = _Cell(value_3893)
                _roots.operands[-1].append(value_3894)
                value_3895 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3895)
                value_3896 = _Cell(value_3895)
                _roots.operands[-1].append(value_3896)
                with _roots.heap.scope_context:
                    try:
                        value_3897 = "clock-outline"
                        value_3898 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3897,))
                        value_3899 = _Cell(value_3898)
                        value_3900 = "medium"
                        value_3901 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3900,))
                        value_3902 = _Cell(value_3901)
                        value_3903 = _Vector([value_3899, value_3902], 2)
                        local_t2p_l16730_e133e7d3ad_3903 = _roots.bind(_Cell(value_3903))
                    finally:
                        _roots.heap.poll()
                    value_3905 = _roots.keep(local_t2p_l16730_e133e7d3ad_3903)
                    value_3906 = _roots.keep(value_3905)
                value_3907 = _Cell(value_3906)
                _roots.operands[-1].append(value_3907)
                value_3908 = _Cell("productIcon")
                _roots.operands[-1].append(value_3908)
                value_3909 = _Cell(True)
                _roots.operands[-1].append(value_3909)
                value_3910 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3894, value_3896, value_3907, value_3908, value_3909)
                _roots.operands[-1].append(value_3910)
                value_3911 = _Cell(value_3910)
                _roots.operands[-1].append(value_3911)
                value_3912 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3883, value_3911)
            with _roots.heap.statement_context:
                value_3913 = state.global_packages_client_ui_primitives_src_icons__ec76d2a5d6.get()
                _roots.operands[-1].append(value_3913)
                value_3914 = _Cell(value_3913)
                _roots.operands[-1].append(value_3914)
                value_3915 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3915)
                value_3916 = _Cell("productIcon")
                _roots.operands[-1].append(value_3916)
                value_3917 = _Cell(2.0)
                _roots.operands[-1].append(value_3917)
                value_3918 = _Cell("")
                _roots.operands[-1].append(value_3918)
                value_3919 = _Cell(True)
                _roots.operands[-1].append(value_3919)
                value_3920 = _Cell(True)
                _roots.operands[-1].append(value_3920)
                def value_3921():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3921()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3922 = _roots.keep(value_3921())
                value_3923 = _Cell(value_3922)
                _roots.operands[-1].append(value_3923)
                value_3924 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3915, value_3916, value_3917, value_3918, value_3919, value_3920, value_3923)
                _roots.operands[-1].append(value_3924)
                value_3925 = _Cell(value_3924)
                _roots.operands[-1].append(value_3925)
                value_3926 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3926)
                value_3927 = _Cell(value_3926)
                _roots.operands[-1].append(value_3927)
                with _roots.heap.scope_context:
                    try:
                        value_3928 = "gauge-outline"
                        value_3929 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3928,))
                        value_3930 = _Cell(value_3929)
                        value_3931 = "regular"
                        value_3932 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3931,))
                        value_3933 = _Cell(value_3932)
                        value_3934 = _Vector([value_3930, value_3933], 2)
                        local_t2p_l16731_125236bbba_3934 = _roots.bind(_Cell(value_3934))
                    finally:
                        _roots.heap.poll()
                    value_3936 = _roots.keep(local_t2p_l16731_125236bbba_3934)
                    value_3937 = _roots.keep(value_3936)
                value_3938 = _Cell(value_3937)
                _roots.operands[-1].append(value_3938)
                value_3939 = _Cell("productIcon")
                _roots.operands[-1].append(value_3939)
                value_3940 = _Cell(True)
                _roots.operands[-1].append(value_3940)
                value_3941 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3925, value_3927, value_3938, value_3939, value_3940)
                _roots.operands[-1].append(value_3941)
                value_3942 = _Cell(value_3941)
                _roots.operands[-1].append(value_3942)
                value_3943 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3914, value_3942)
            with _roots.heap.statement_context:
                value_3944 = state.global_packages_client_ui_primitives_src_icons__a85d54bb6f.get()
                _roots.operands[-1].append(value_3944)
                value_3945 = _Cell(value_3944)
                _roots.operands[-1].append(value_3945)
                value_3946 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3946)
                value_3947 = _Cell("productIcon")
                _roots.operands[-1].append(value_3947)
                value_3948 = _Cell(2.0)
                _roots.operands[-1].append(value_3948)
                value_3949 = _Cell("")
                _roots.operands[-1].append(value_3949)
                value_3950 = _Cell(True)
                _roots.operands[-1].append(value_3950)
                value_3951 = _Cell(True)
                _roots.operands[-1].append(value_3951)
                def value_3952():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3952()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3953 = _roots.keep(value_3952())
                value_3954 = _Cell(value_3953)
                _roots.operands[-1].append(value_3954)
                value_3955 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3946, value_3947, value_3948, value_3949, value_3950, value_3951, value_3954)
                _roots.operands[-1].append(value_3955)
                value_3956 = _Cell(value_3955)
                _roots.operands[-1].append(value_3956)
                value_3957 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3957)
                value_3958 = _Cell(value_3957)
                _roots.operands[-1].append(value_3958)
                with _roots.heap.scope_context:
                    try:
                        value_3959 = "gauge-outline"
                        value_3960 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3959,))
                        value_3961 = _Cell(value_3960)
                        value_3962 = "medium"
                        value_3963 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3962,))
                        value_3964 = _Cell(value_3963)
                        value_3965 = _Vector([value_3961, value_3964], 2)
                        local_t2p_l16732_1f8ab3d420_3965 = _roots.bind(_Cell(value_3965))
                    finally:
                        _roots.heap.poll()
                    value_3967 = _roots.keep(local_t2p_l16732_1f8ab3d420_3965)
                    value_3968 = _roots.keep(value_3967)
                value_3969 = _Cell(value_3968)
                _roots.operands[-1].append(value_3969)
                value_3970 = _Cell("productIcon")
                _roots.operands[-1].append(value_3970)
                value_3971 = _Cell(True)
                _roots.operands[-1].append(value_3971)
                value_3972 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3956, value_3958, value_3969, value_3970, value_3971)
                _roots.operands[-1].append(value_3972)
                value_3973 = _Cell(value_3972)
                _roots.operands[-1].append(value_3973)
                value_3974 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3945, value_3973)
            with _roots.heap.statement_context:
                value_3975 = state.global_packages_client_ui_primitives_src_icons__1dda8dcd31.get()
                _roots.operands[-1].append(value_3975)
                value_3976 = _Cell(value_3975)
                _roots.operands[-1].append(value_3976)
                value_3977 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_3977)
                value_3978 = _Cell("productIcon")
                _roots.operands[-1].append(value_3978)
                value_3979 = _Cell(2.0)
                _roots.operands[-1].append(value_3979)
                value_3980 = _Cell("")
                _roots.operands[-1].append(value_3980)
                value_3981 = _Cell(True)
                _roots.operands[-1].append(value_3981)
                value_3982 = _Cell(True)
                _roots.operands[-1].append(value_3982)
                def value_3983():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_3983()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_3984 = _roots.keep(value_3983())
                value_3985 = _Cell(value_3984)
                _roots.operands[-1].append(value_3985)
                value_3986 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_3977, value_3978, value_3979, value_3980, value_3981, value_3982, value_3985)
                _roots.operands[-1].append(value_3986)
                value_3987 = _Cell(value_3986)
                _roots.operands[-1].append(value_3987)
                value_3988 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_3988)
                value_3989 = _Cell(value_3988)
                _roots.operands[-1].append(value_3989)
                with _roots.heap.scope_context:
                    try:
                        value_3990 = "send-outline"
                        value_3991 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3990,))
                        value_3992 = _Cell(value_3991)
                        value_3993 = "regular"
                        value_3994 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3993,))
                        value_3995 = _Cell(value_3994)
                        value_3996 = _Vector([value_3992, value_3995], 2)
                        local_t2p_l16733_d8836e2090_3996 = _roots.bind(_Cell(value_3996))
                    finally:
                        _roots.heap.poll()
                    value_3998 = _roots.keep(local_t2p_l16733_d8836e2090_3996)
                    value_3999 = _roots.keep(value_3998)
                value_4000 = _Cell(value_3999)
                _roots.operands[-1].append(value_4000)
                value_4001 = _Cell("productIcon")
                _roots.operands[-1].append(value_4001)
                value_4002 = _Cell(True)
                _roots.operands[-1].append(value_4002)
                value_4003 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_3987, value_3989, value_4000, value_4001, value_4002)
                _roots.operands[-1].append(value_4003)
                value_4004 = _Cell(value_4003)
                _roots.operands[-1].append(value_4004)
                value_4005 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_3976, value_4004)
            with _roots.heap.statement_context:
                value_4006 = state.global_packages_client_ui_primitives_src_icons__626a095b87.get()
                _roots.operands[-1].append(value_4006)
                value_4007 = _Cell(value_4006)
                _roots.operands[-1].append(value_4007)
                value_4008 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4008)
                value_4009 = _Cell("productIcon")
                _roots.operands[-1].append(value_4009)
                value_4010 = _Cell(2.0)
                _roots.operands[-1].append(value_4010)
                value_4011 = _Cell("")
                _roots.operands[-1].append(value_4011)
                value_4012 = _Cell(True)
                _roots.operands[-1].append(value_4012)
                value_4013 = _Cell(True)
                _roots.operands[-1].append(value_4013)
                def value_4014():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4014()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4015 = _roots.keep(value_4014())
                value_4016 = _Cell(value_4015)
                _roots.operands[-1].append(value_4016)
                value_4017 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4008, value_4009, value_4010, value_4011, value_4012, value_4013, value_4016)
                _roots.operands[-1].append(value_4017)
                value_4018 = _Cell(value_4017)
                _roots.operands[-1].append(value_4018)
                value_4019 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4019)
                value_4020 = _Cell(value_4019)
                _roots.operands[-1].append(value_4020)
                with _roots.heap.scope_context:
                    try:
                        value_4021 = "send-outline"
                        value_4022 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4021,))
                        value_4023 = _Cell(value_4022)
                        value_4024 = "medium"
                        value_4025 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4024,))
                        value_4026 = _Cell(value_4025)
                        value_4027 = _Vector([value_4023, value_4026], 2)
                        local_t2p_l16734_22dd23c5da_4027 = _roots.bind(_Cell(value_4027))
                    finally:
                        _roots.heap.poll()
                    value_4029 = _roots.keep(local_t2p_l16734_22dd23c5da_4027)
                    value_4030 = _roots.keep(value_4029)
                value_4031 = _Cell(value_4030)
                _roots.operands[-1].append(value_4031)
                value_4032 = _Cell("productIcon")
                _roots.operands[-1].append(value_4032)
                value_4033 = _Cell(True)
                _roots.operands[-1].append(value_4033)
                value_4034 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4018, value_4020, value_4031, value_4032, value_4033)
                _roots.operands[-1].append(value_4034)
                value_4035 = _Cell(value_4034)
                _roots.operands[-1].append(value_4035)
                value_4036 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4007, value_4035)
            with _roots.heap.statement_context:
                value_4037 = state.global_packages_client_ui_primitives_src_icons__cd7b1a129b.get()
                _roots.operands[-1].append(value_4037)
                value_4038 = _Cell(value_4037)
                _roots.operands[-1].append(value_4038)
                value_4039 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4039)
                value_4040 = _Cell("productIcon")
                _roots.operands[-1].append(value_4040)
                value_4041 = _Cell(2.0)
                _roots.operands[-1].append(value_4041)
                value_4042 = _Cell("")
                _roots.operands[-1].append(value_4042)
                value_4043 = _Cell(True)
                _roots.operands[-1].append(value_4043)
                value_4044 = _Cell(True)
                _roots.operands[-1].append(value_4044)
                def value_4045():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4045()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4046 = _roots.keep(value_4045())
                value_4047 = _Cell(value_4046)
                _roots.operands[-1].append(value_4047)
                value_4048 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4039, value_4040, value_4041, value_4042, value_4043, value_4044, value_4047)
                _roots.operands[-1].append(value_4048)
                value_4049 = _Cell(value_4048)
                _roots.operands[-1].append(value_4049)
                value_4050 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4050)
                value_4051 = _Cell(value_4050)
                _roots.operands[-1].append(value_4051)
                with _roots.heap.scope_context:
                    try:
                        value_4052 = "queue-outline"
                        value_4053 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4052,))
                        value_4054 = _Cell(value_4053)
                        value_4055 = "regular"
                        value_4056 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4055,))
                        value_4057 = _Cell(value_4056)
                        value_4058 = _Vector([value_4054, value_4057], 2)
                        local_t2p_l16735_2d6642fe09_4058 = _roots.bind(_Cell(value_4058))
                    finally:
                        _roots.heap.poll()
                    value_4060 = _roots.keep(local_t2p_l16735_2d6642fe09_4058)
                    value_4061 = _roots.keep(value_4060)
                value_4062 = _Cell(value_4061)
                _roots.operands[-1].append(value_4062)
                value_4063 = _Cell("productIcon")
                _roots.operands[-1].append(value_4063)
                value_4064 = _Cell(True)
                _roots.operands[-1].append(value_4064)
                value_4065 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4049, value_4051, value_4062, value_4063, value_4064)
                _roots.operands[-1].append(value_4065)
                value_4066 = _Cell(value_4065)
                _roots.operands[-1].append(value_4066)
                value_4067 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4038, value_4066)
            with _roots.heap.statement_context:
                value_4068 = state.global_packages_client_ui_primitives_src_icons__c38f3a368c.get()
                _roots.operands[-1].append(value_4068)
                value_4069 = _Cell(value_4068)
                _roots.operands[-1].append(value_4069)
                value_4070 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4070)
                value_4071 = _Cell("productIcon")
                _roots.operands[-1].append(value_4071)
                value_4072 = _Cell(2.0)
                _roots.operands[-1].append(value_4072)
                value_4073 = _Cell("")
                _roots.operands[-1].append(value_4073)
                value_4074 = _Cell(True)
                _roots.operands[-1].append(value_4074)
                value_4075 = _Cell(True)
                _roots.operands[-1].append(value_4075)
                def value_4076():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4076()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4077 = _roots.keep(value_4076())
                value_4078 = _Cell(value_4077)
                _roots.operands[-1].append(value_4078)
                value_4079 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4070, value_4071, value_4072, value_4073, value_4074, value_4075, value_4078)
                _roots.operands[-1].append(value_4079)
                value_4080 = _Cell(value_4079)
                _roots.operands[-1].append(value_4080)
                value_4081 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4081)
                value_4082 = _Cell(value_4081)
                _roots.operands[-1].append(value_4082)
                with _roots.heap.scope_context:
                    try:
                        value_4083 = "queue-outline"
                        value_4084 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4083,))
                        value_4085 = _Cell(value_4084)
                        value_4086 = "medium"
                        value_4087 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4086,))
                        value_4088 = _Cell(value_4087)
                        value_4089 = _Vector([value_4085, value_4088], 2)
                        local_t2p_l16736_513c12df6e_4089 = _roots.bind(_Cell(value_4089))
                    finally:
                        _roots.heap.poll()
                    value_4091 = _roots.keep(local_t2p_l16736_513c12df6e_4089)
                    value_4092 = _roots.keep(value_4091)
                value_4093 = _Cell(value_4092)
                _roots.operands[-1].append(value_4093)
                value_4094 = _Cell("productIcon")
                _roots.operands[-1].append(value_4094)
                value_4095 = _Cell(True)
                _roots.operands[-1].append(value_4095)
                value_4096 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4080, value_4082, value_4093, value_4094, value_4095)
                _roots.operands[-1].append(value_4096)
                value_4097 = _Cell(value_4096)
                _roots.operands[-1].append(value_4097)
                value_4098 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4069, value_4097)
            with _roots.heap.statement_context:
                value_4099 = state.global_packages_client_ui_primitives_src_icons__c4f3258ea6.get()
                _roots.operands[-1].append(value_4099)
                value_4100 = _Cell(value_4099)
                _roots.operands[-1].append(value_4100)
                value_4101 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4101)
                value_4102 = _Cell("productIcon")
                _roots.operands[-1].append(value_4102)
                value_4103 = _Cell(2.0)
                _roots.operands[-1].append(value_4103)
                value_4104 = _Cell("")
                _roots.operands[-1].append(value_4104)
                value_4105 = _Cell(True)
                _roots.operands[-1].append(value_4105)
                value_4106 = _Cell(True)
                _roots.operands[-1].append(value_4106)
                def value_4107():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4107()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4108 = _roots.keep(value_4107())
                value_4109 = _Cell(value_4108)
                _roots.operands[-1].append(value_4109)
                value_4110 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4101, value_4102, value_4103, value_4104, value_4105, value_4106, value_4109)
                _roots.operands[-1].append(value_4110)
                value_4111 = _Cell(value_4110)
                _roots.operands[-1].append(value_4111)
                value_4112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4112)
                value_4113 = _Cell(value_4112)
                _roots.operands[-1].append(value_4113)
                with _roots.heap.scope_context:
                    try:
                        value_4114 = "checklist-outline"
                        value_4115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4114,))
                        value_4116 = _Cell(value_4115)
                        value_4117 = "regular"
                        value_4118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4117,))
                        value_4119 = _Cell(value_4118)
                        value_4120 = _Vector([value_4116, value_4119], 2)
                        local_t2p_l16737_42b2dda99e_4120 = _roots.bind(_Cell(value_4120))
                    finally:
                        _roots.heap.poll()
                    value_4122 = _roots.keep(local_t2p_l16737_42b2dda99e_4120)
                    value_4123 = _roots.keep(value_4122)
                value_4124 = _Cell(value_4123)
                _roots.operands[-1].append(value_4124)
                value_4125 = _Cell("productIcon")
                _roots.operands[-1].append(value_4125)
                value_4126 = _Cell(True)
                _roots.operands[-1].append(value_4126)
                value_4127 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4111, value_4113, value_4124, value_4125, value_4126)
                _roots.operands[-1].append(value_4127)
                value_4128 = _Cell(value_4127)
                _roots.operands[-1].append(value_4128)
                value_4129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4100, value_4128)
            with _roots.heap.statement_context:
                value_4130 = state.global_packages_client_ui_primitives_src_icons__b17dd09e46.get()
                _roots.operands[-1].append(value_4130)
                value_4131 = _Cell(value_4130)
                _roots.operands[-1].append(value_4131)
                value_4132 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4132)
                value_4133 = _Cell("productIcon")
                _roots.operands[-1].append(value_4133)
                value_4134 = _Cell(2.0)
                _roots.operands[-1].append(value_4134)
                value_4135 = _Cell("")
                _roots.operands[-1].append(value_4135)
                value_4136 = _Cell(True)
                _roots.operands[-1].append(value_4136)
                value_4137 = _Cell(True)
                _roots.operands[-1].append(value_4137)
                def value_4138():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4138()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4139 = _roots.keep(value_4138())
                value_4140 = _Cell(value_4139)
                _roots.operands[-1].append(value_4140)
                value_4141 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4132, value_4133, value_4134, value_4135, value_4136, value_4137, value_4140)
                _roots.operands[-1].append(value_4141)
                value_4142 = _Cell(value_4141)
                _roots.operands[-1].append(value_4142)
                value_4143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4143)
                value_4144 = _Cell(value_4143)
                _roots.operands[-1].append(value_4144)
                with _roots.heap.scope_context:
                    try:
                        value_4145 = "checklist-outline"
                        value_4146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4145,))
                        value_4147 = _Cell(value_4146)
                        value_4148 = "medium"
                        value_4149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4148,))
                        value_4150 = _Cell(value_4149)
                        value_4151 = _Vector([value_4147, value_4150], 2)
                        local_t2p_l16738_199c1fa9af_4151 = _roots.bind(_Cell(value_4151))
                    finally:
                        _roots.heap.poll()
                    value_4153 = _roots.keep(local_t2p_l16738_199c1fa9af_4151)
                    value_4154 = _roots.keep(value_4153)
                value_4155 = _Cell(value_4154)
                _roots.operands[-1].append(value_4155)
                value_4156 = _Cell("productIcon")
                _roots.operands[-1].append(value_4156)
                value_4157 = _Cell(True)
                _roots.operands[-1].append(value_4157)
                value_4158 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4142, value_4144, value_4155, value_4156, value_4157)
                _roots.operands[-1].append(value_4158)
                value_4159 = _Cell(value_4158)
                _roots.operands[-1].append(value_4159)
                value_4160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4131, value_4159)
            with _roots.heap.statement_context:
                value_4161 = state.global_packages_client_ui_primitives_src_icons__1a79db4438.get()
                _roots.operands[-1].append(value_4161)
                value_4162 = _Cell(value_4161)
                _roots.operands[-1].append(value_4162)
                value_4163 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4163)
                value_4164 = _Cell("productIcon")
                _roots.operands[-1].append(value_4164)
                value_4165 = _Cell(2.0)
                _roots.operands[-1].append(value_4165)
                value_4166 = _Cell("")
                _roots.operands[-1].append(value_4166)
                value_4167 = _Cell(True)
                _roots.operands[-1].append(value_4167)
                value_4168 = _Cell(True)
                _roots.operands[-1].append(value_4168)
                def value_4169():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4169()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4170 = _roots.keep(value_4169())
                value_4171 = _Cell(value_4170)
                _roots.operands[-1].append(value_4171)
                value_4172 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4163, value_4164, value_4165, value_4166, value_4167, value_4168, value_4171)
                _roots.operands[-1].append(value_4172)
                value_4173 = _Cell(value_4172)
                _roots.operands[-1].append(value_4173)
                value_4174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4174)
                value_4175 = _Cell(value_4174)
                _roots.operands[-1].append(value_4175)
                with _roots.heap.scope_context:
                    try:
                        value_4176 = "list-pen-outline"
                        value_4177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4176,))
                        value_4178 = _Cell(value_4177)
                        value_4179 = "regular"
                        value_4180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4179,))
                        value_4181 = _Cell(value_4180)
                        value_4182 = _Vector([value_4178, value_4181], 2)
                        local_t2p_l16739_890c13a636_4182 = _roots.bind(_Cell(value_4182))
                    finally:
                        _roots.heap.poll()
                    value_4184 = _roots.keep(local_t2p_l16739_890c13a636_4182)
                    value_4185 = _roots.keep(value_4184)
                value_4186 = _Cell(value_4185)
                _roots.operands[-1].append(value_4186)
                value_4187 = _Cell("productIcon")
                _roots.operands[-1].append(value_4187)
                value_4188 = _Cell(True)
                _roots.operands[-1].append(value_4188)
                value_4189 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4173, value_4175, value_4186, value_4187, value_4188)
                _roots.operands[-1].append(value_4189)
                value_4190 = _Cell(value_4189)
                _roots.operands[-1].append(value_4190)
                value_4191 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4162, value_4190)
            with _roots.heap.statement_context:
                value_4192 = state.global_packages_client_ui_primitives_src_icons__b55c59a9e8.get()
                _roots.operands[-1].append(value_4192)
                value_4193 = _Cell(value_4192)
                _roots.operands[-1].append(value_4193)
                value_4194 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4194)
                value_4195 = _Cell("productIcon")
                _roots.operands[-1].append(value_4195)
                value_4196 = _Cell(2.0)
                _roots.operands[-1].append(value_4196)
                value_4197 = _Cell("")
                _roots.operands[-1].append(value_4197)
                value_4198 = _Cell(True)
                _roots.operands[-1].append(value_4198)
                value_4199 = _Cell(True)
                _roots.operands[-1].append(value_4199)
                def value_4200():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4200()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4201 = _roots.keep(value_4200())
                value_4202 = _Cell(value_4201)
                _roots.operands[-1].append(value_4202)
                value_4203 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4194, value_4195, value_4196, value_4197, value_4198, value_4199, value_4202)
                _roots.operands[-1].append(value_4203)
                value_4204 = _Cell(value_4203)
                _roots.operands[-1].append(value_4204)
                value_4205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4205)
                value_4206 = _Cell(value_4205)
                _roots.operands[-1].append(value_4206)
                with _roots.heap.scope_context:
                    try:
                        value_4207 = "list-pen-outline"
                        value_4208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4207,))
                        value_4209 = _Cell(value_4208)
                        value_4210 = "medium"
                        value_4211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4210,))
                        value_4212 = _Cell(value_4211)
                        value_4213 = _Vector([value_4209, value_4212], 2)
                        local_t2p_l16740_e2e21318b2_4213 = _roots.bind(_Cell(value_4213))
                    finally:
                        _roots.heap.poll()
                    value_4215 = _roots.keep(local_t2p_l16740_e2e21318b2_4213)
                    value_4216 = _roots.keep(value_4215)
                value_4217 = _Cell(value_4216)
                _roots.operands[-1].append(value_4217)
                value_4218 = _Cell("productIcon")
                _roots.operands[-1].append(value_4218)
                value_4219 = _Cell(True)
                _roots.operands[-1].append(value_4219)
                value_4220 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4204, value_4206, value_4217, value_4218, value_4219)
                _roots.operands[-1].append(value_4220)
                value_4221 = _Cell(value_4220)
                _roots.operands[-1].append(value_4221)
                value_4222 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4193, value_4221)
            with _roots.heap.statement_context:
                value_4223 = state.global_packages_client_ui_primitives_src_icons__97722029df.get()
                _roots.operands[-1].append(value_4223)
                value_4224 = _Cell(value_4223)
                _roots.operands[-1].append(value_4224)
                value_4225 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4225)
                value_4226 = _Cell("productIcon")
                _roots.operands[-1].append(value_4226)
                value_4227 = _Cell(2.0)
                _roots.operands[-1].append(value_4227)
                value_4228 = _Cell("")
                _roots.operands[-1].append(value_4228)
                value_4229 = _Cell(True)
                _roots.operands[-1].append(value_4229)
                value_4230 = _Cell(True)
                _roots.operands[-1].append(value_4230)
                def value_4231():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4231()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4232 = _roots.keep(value_4231())
                value_4233 = _Cell(value_4232)
                _roots.operands[-1].append(value_4233)
                value_4234 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4225, value_4226, value_4227, value_4228, value_4229, value_4230, value_4233)
                _roots.operands[-1].append(value_4234)
                value_4235 = _Cell(value_4234)
                _roots.operands[-1].append(value_4235)
                value_4236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4236)
                value_4237 = _Cell(value_4236)
                _roots.operands[-1].append(value_4237)
                with _roots.heap.scope_context:
                    try:
                        value_4238 = "goal-outline"
                        value_4239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4238,))
                        value_4240 = _Cell(value_4239)
                        value_4241 = "regular"
                        value_4242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4241,))
                        value_4243 = _Cell(value_4242)
                        value_4244 = _Vector([value_4240, value_4243], 2)
                        local_t2p_l16741_c03285cf3b_4244 = _roots.bind(_Cell(value_4244))
                    finally:
                        _roots.heap.poll()
                    value_4246 = _roots.keep(local_t2p_l16741_c03285cf3b_4244)
                    value_4247 = _roots.keep(value_4246)
                value_4248 = _Cell(value_4247)
                _roots.operands[-1].append(value_4248)
                value_4249 = _Cell("productIcon")
                _roots.operands[-1].append(value_4249)
                value_4250 = _Cell(True)
                _roots.operands[-1].append(value_4250)
                value_4251 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4235, value_4237, value_4248, value_4249, value_4250)
                _roots.operands[-1].append(value_4251)
                value_4252 = _Cell(value_4251)
                _roots.operands[-1].append(value_4252)
                value_4253 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4224, value_4252)
            with _roots.heap.statement_context:
                value_4254 = state.global_packages_client_ui_primitives_src_icons__48b7d5192b.get()
                _roots.operands[-1].append(value_4254)
                value_4255 = _Cell(value_4254)
                _roots.operands[-1].append(value_4255)
                value_4256 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4256)
                value_4257 = _Cell("productIcon")
                _roots.operands[-1].append(value_4257)
                value_4258 = _Cell(2.0)
                _roots.operands[-1].append(value_4258)
                value_4259 = _Cell("")
                _roots.operands[-1].append(value_4259)
                value_4260 = _Cell(True)
                _roots.operands[-1].append(value_4260)
                value_4261 = _Cell(True)
                _roots.operands[-1].append(value_4261)
                def value_4262():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4262()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4263 = _roots.keep(value_4262())
                value_4264 = _Cell(value_4263)
                _roots.operands[-1].append(value_4264)
                value_4265 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4256, value_4257, value_4258, value_4259, value_4260, value_4261, value_4264)
                _roots.operands[-1].append(value_4265)
                value_4266 = _Cell(value_4265)
                _roots.operands[-1].append(value_4266)
                value_4267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4267)
                value_4268 = _Cell(value_4267)
                _roots.operands[-1].append(value_4268)
                with _roots.heap.scope_context:
                    try:
                        value_4269 = "goal-outline"
                        value_4270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4269,))
                        value_4271 = _Cell(value_4270)
                        value_4272 = "medium"
                        value_4273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4272,))
                        value_4274 = _Cell(value_4273)
                        value_4275 = _Vector([value_4271, value_4274], 2)
                        local_t2p_l16742_ac5196cd4a_4275 = _roots.bind(_Cell(value_4275))
                    finally:
                        _roots.heap.poll()
                    value_4277 = _roots.keep(local_t2p_l16742_ac5196cd4a_4275)
                    value_4278 = _roots.keep(value_4277)
                value_4279 = _Cell(value_4278)
                _roots.operands[-1].append(value_4279)
                value_4280 = _Cell("productIcon")
                _roots.operands[-1].append(value_4280)
                value_4281 = _Cell(True)
                _roots.operands[-1].append(value_4281)
                value_4282 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4266, value_4268, value_4279, value_4280, value_4281)
                _roots.operands[-1].append(value_4282)
                value_4283 = _Cell(value_4282)
                _roots.operands[-1].append(value_4283)
                value_4284 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4255, value_4283)
            with _roots.heap.statement_context:
                value_4285 = state.global_packages_client_ui_primitives_src_icons__ac6cfd89d6.get()
                _roots.operands[-1].append(value_4285)
                value_4286 = _Cell(value_4285)
                _roots.operands[-1].append(value_4286)
                value_4287 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4287)
                value_4288 = _Cell("productIcon")
                _roots.operands[-1].append(value_4288)
                value_4289 = _Cell(2.0)
                _roots.operands[-1].append(value_4289)
                value_4290 = _Cell("")
                _roots.operands[-1].append(value_4290)
                value_4291 = _Cell(True)
                _roots.operands[-1].append(value_4291)
                value_4292 = _Cell(True)
                _roots.operands[-1].append(value_4292)
                def value_4293():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4293()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4294 = _roots.keep(value_4293())
                value_4295 = _Cell(value_4294)
                _roots.operands[-1].append(value_4295)
                value_4296 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4287, value_4288, value_4289, value_4290, value_4291, value_4292, value_4295)
                _roots.operands[-1].append(value_4296)
                value_4297 = _Cell(value_4296)
                _roots.operands[-1].append(value_4297)
                value_4298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4298)
                value_4299 = _Cell(value_4298)
                _roots.operands[-1].append(value_4299)
                with _roots.heap.scope_context:
                    try:
                        value_4300 = "sparkle"
                        value_4301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4300,))
                        value_4302 = _Cell(value_4301)
                        value_4303 = "regular"
                        value_4304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4303,))
                        value_4305 = _Cell(value_4304)
                        value_4306 = _Vector([value_4302, value_4305], 2)
                        local_t2p_l16743_ae202b5970_4306 = _roots.bind(_Cell(value_4306))
                    finally:
                        _roots.heap.poll()
                    value_4308 = _roots.keep(local_t2p_l16743_ae202b5970_4306)
                    value_4309 = _roots.keep(value_4308)
                value_4310 = _Cell(value_4309)
                _roots.operands[-1].append(value_4310)
                value_4311 = _Cell("productIcon")
                _roots.operands[-1].append(value_4311)
                value_4312 = _Cell(True)
                _roots.operands[-1].append(value_4312)
                value_4313 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4297, value_4299, value_4310, value_4311, value_4312)
                _roots.operands[-1].append(value_4313)
                value_4314 = _Cell(value_4313)
                _roots.operands[-1].append(value_4314)
                value_4315 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4286, value_4314)
            with _roots.heap.statement_context:
                value_4316 = state.global_packages_client_ui_primitives_src_icons__aafb6eed8f.get()
                _roots.operands[-1].append(value_4316)
                value_4317 = _Cell(value_4316)
                _roots.operands[-1].append(value_4317)
                value_4318 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4318)
                value_4319 = _Cell("productIcon")
                _roots.operands[-1].append(value_4319)
                value_4320 = _Cell(2.0)
                _roots.operands[-1].append(value_4320)
                value_4321 = _Cell("")
                _roots.operands[-1].append(value_4321)
                value_4322 = _Cell(True)
                _roots.operands[-1].append(value_4322)
                value_4323 = _Cell(True)
                _roots.operands[-1].append(value_4323)
                def value_4324():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4324()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4325 = _roots.keep(value_4324())
                value_4326 = _Cell(value_4325)
                _roots.operands[-1].append(value_4326)
                value_4327 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4318, value_4319, value_4320, value_4321, value_4322, value_4323, value_4326)
                _roots.operands[-1].append(value_4327)
                value_4328 = _Cell(value_4327)
                _roots.operands[-1].append(value_4328)
                value_4329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4329)
                value_4330 = _Cell(value_4329)
                _roots.operands[-1].append(value_4330)
                with _roots.heap.scope_context:
                    try:
                        value_4331 = "sparkle"
                        value_4332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4331,))
                        value_4333 = _Cell(value_4332)
                        value_4334 = "medium"
                        value_4335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4334,))
                        value_4336 = _Cell(value_4335)
                        value_4337 = _Vector([value_4333, value_4336], 2)
                        local_t2p_l16744_0b0703f10d_4337 = _roots.bind(_Cell(value_4337))
                    finally:
                        _roots.heap.poll()
                    value_4339 = _roots.keep(local_t2p_l16744_0b0703f10d_4337)
                    value_4340 = _roots.keep(value_4339)
                value_4341 = _Cell(value_4340)
                _roots.operands[-1].append(value_4341)
                value_4342 = _Cell("productIcon")
                _roots.operands[-1].append(value_4342)
                value_4343 = _Cell(True)
                _roots.operands[-1].append(value_4343)
                value_4344 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4328, value_4330, value_4341, value_4342, value_4343)
                _roots.operands[-1].append(value_4344)
                value_4345 = _Cell(value_4344)
                _roots.operands[-1].append(value_4345)
                value_4346 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4317, value_4345)
            with _roots.heap.statement_context:
                value_4347 = state.global_packages_client_ui_primitives_src_icons__0d6383442b.get()
                _roots.operands[-1].append(value_4347)
                value_4348 = _Cell(value_4347)
                _roots.operands[-1].append(value_4348)
                value_4349 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4349)
                value_4350 = _Cell("productIcon")
                _roots.operands[-1].append(value_4350)
                value_4351 = _Cell(2.0)
                _roots.operands[-1].append(value_4351)
                value_4352 = _Cell("")
                _roots.operands[-1].append(value_4352)
                value_4353 = _Cell(True)
                _roots.operands[-1].append(value_4353)
                value_4354 = _Cell(True)
                _roots.operands[-1].append(value_4354)
                def value_4355():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4355()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4356 = _roots.keep(value_4355())
                value_4357 = _Cell(value_4356)
                _roots.operands[-1].append(value_4357)
                value_4358 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4349, value_4350, value_4351, value_4352, value_4353, value_4354, value_4357)
                _roots.operands[-1].append(value_4358)
                value_4359 = _Cell(value_4358)
                _roots.operands[-1].append(value_4359)
                value_4360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4360)
                value_4361 = _Cell(value_4360)
                _roots.operands[-1].append(value_4361)
                with _roots.heap.scope_context:
                    try:
                        value_4362 = "inspect-outline"
                        value_4363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4362,))
                        value_4364 = _Cell(value_4363)
                        value_4365 = "regular"
                        value_4366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4365,))
                        value_4367 = _Cell(value_4366)
                        value_4368 = _Vector([value_4364, value_4367], 2)
                        local_t2p_l16745_9c346be765_4368 = _roots.bind(_Cell(value_4368))
                    finally:
                        _roots.heap.poll()
                    value_4370 = _roots.keep(local_t2p_l16745_9c346be765_4368)
                    value_4371 = _roots.keep(value_4370)
                value_4372 = _Cell(value_4371)
                _roots.operands[-1].append(value_4372)
                value_4373 = _Cell("productIcon")
                _roots.operands[-1].append(value_4373)
                value_4374 = _Cell(True)
                _roots.operands[-1].append(value_4374)
                value_4375 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4359, value_4361, value_4372, value_4373, value_4374)
                _roots.operands[-1].append(value_4375)
                value_4376 = _Cell(value_4375)
                _roots.operands[-1].append(value_4376)
                value_4377 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4348, value_4376)
            with _roots.heap.statement_context:
                value_4378 = state.global_packages_client_ui_primitives_src_icons__60794476ff.get()
                _roots.operands[-1].append(value_4378)
                value_4379 = _Cell(value_4378)
                _roots.operands[-1].append(value_4379)
                value_4380 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4380)
                value_4381 = _Cell("productIcon")
                _roots.operands[-1].append(value_4381)
                value_4382 = _Cell(2.0)
                _roots.operands[-1].append(value_4382)
                value_4383 = _Cell("")
                _roots.operands[-1].append(value_4383)
                value_4384 = _Cell(True)
                _roots.operands[-1].append(value_4384)
                value_4385 = _Cell(True)
                _roots.operands[-1].append(value_4385)
                def value_4386():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4386()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4387 = _roots.keep(value_4386())
                value_4388 = _Cell(value_4387)
                _roots.operands[-1].append(value_4388)
                value_4389 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4380, value_4381, value_4382, value_4383, value_4384, value_4385, value_4388)
                _roots.operands[-1].append(value_4389)
                value_4390 = _Cell(value_4389)
                _roots.operands[-1].append(value_4390)
                value_4391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4391)
                value_4392 = _Cell(value_4391)
                _roots.operands[-1].append(value_4392)
                with _roots.heap.scope_context:
                    try:
                        value_4393 = "inspect-outline"
                        value_4394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4393,))
                        value_4395 = _Cell(value_4394)
                        value_4396 = "medium"
                        value_4397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4396,))
                        value_4398 = _Cell(value_4397)
                        value_4399 = _Vector([value_4395, value_4398], 2)
                        local_t2p_l16746_af92422f1e_4399 = _roots.bind(_Cell(value_4399))
                    finally:
                        _roots.heap.poll()
                    value_4401 = _roots.keep(local_t2p_l16746_af92422f1e_4399)
                    value_4402 = _roots.keep(value_4401)
                value_4403 = _Cell(value_4402)
                _roots.operands[-1].append(value_4403)
                value_4404 = _Cell("productIcon")
                _roots.operands[-1].append(value_4404)
                value_4405 = _Cell(True)
                _roots.operands[-1].append(value_4405)
                value_4406 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4390, value_4392, value_4403, value_4404, value_4405)
                _roots.operands[-1].append(value_4406)
                value_4407 = _Cell(value_4406)
                _roots.operands[-1].append(value_4407)
                value_4408 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4379, value_4407)
            with _roots.heap.statement_context:
                value_4409 = state.global_packages_client_ui_primitives_src_icons__45215d619a.get()
                _roots.operands[-1].append(value_4409)
                value_4410 = _Cell(value_4409)
                _roots.operands[-1].append(value_4410)
                value_4411 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4411)
                value_4412 = _Cell("productIcon")
                _roots.operands[-1].append(value_4412)
                value_4413 = _Cell(2.0)
                _roots.operands[-1].append(value_4413)
                value_4414 = _Cell("")
                _roots.operands[-1].append(value_4414)
                value_4415 = _Cell(True)
                _roots.operands[-1].append(value_4415)
                value_4416 = _Cell(True)
                _roots.operands[-1].append(value_4416)
                def value_4417():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4417()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4418 = _roots.keep(value_4417())
                value_4419 = _Cell(value_4418)
                _roots.operands[-1].append(value_4419)
                value_4420 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4411, value_4412, value_4413, value_4414, value_4415, value_4416, value_4419)
                _roots.operands[-1].append(value_4420)
                value_4421 = _Cell(value_4420)
                _roots.operands[-1].append(value_4421)
                value_4422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4422)
                value_4423 = _Cell(value_4422)
                _roots.operands[-1].append(value_4423)
                with _roots.heap.scope_context:
                    try:
                        value_4424 = "skill-outline"
                        value_4425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4424,))
                        value_4426 = _Cell(value_4425)
                        value_4427 = "regular"
                        value_4428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4427,))
                        value_4429 = _Cell(value_4428)
                        value_4430 = _Vector([value_4426, value_4429], 2)
                        local_t2p_l16747_50ac800aac_4430 = _roots.bind(_Cell(value_4430))
                    finally:
                        _roots.heap.poll()
                    value_4432 = _roots.keep(local_t2p_l16747_50ac800aac_4430)
                    value_4433 = _roots.keep(value_4432)
                value_4434 = _Cell(value_4433)
                _roots.operands[-1].append(value_4434)
                value_4435 = _Cell("productIcon")
                _roots.operands[-1].append(value_4435)
                value_4436 = _Cell(True)
                _roots.operands[-1].append(value_4436)
                value_4437 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4421, value_4423, value_4434, value_4435, value_4436)
                _roots.operands[-1].append(value_4437)
                value_4438 = _Cell(value_4437)
                _roots.operands[-1].append(value_4438)
                value_4439 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4410, value_4438)
            with _roots.heap.statement_context:
                value_4440 = state.global_packages_client_ui_primitives_src_icons__7b6d1e5d58.get()
                _roots.operands[-1].append(value_4440)
                value_4441 = _Cell(value_4440)
                _roots.operands[-1].append(value_4441)
                value_4442 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4442)
                value_4443 = _Cell("productIcon")
                _roots.operands[-1].append(value_4443)
                value_4444 = _Cell(2.0)
                _roots.operands[-1].append(value_4444)
                value_4445 = _Cell("")
                _roots.operands[-1].append(value_4445)
                value_4446 = _Cell(True)
                _roots.operands[-1].append(value_4446)
                value_4447 = _Cell(True)
                _roots.operands[-1].append(value_4447)
                def value_4448():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4448()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4449 = _roots.keep(value_4448())
                value_4450 = _Cell(value_4449)
                _roots.operands[-1].append(value_4450)
                value_4451 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4442, value_4443, value_4444, value_4445, value_4446, value_4447, value_4450)
                _roots.operands[-1].append(value_4451)
                value_4452 = _Cell(value_4451)
                _roots.operands[-1].append(value_4452)
                value_4453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4453)
                value_4454 = _Cell(value_4453)
                _roots.operands[-1].append(value_4454)
                with _roots.heap.scope_context:
                    try:
                        value_4455 = "skill-outline"
                        value_4456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4455,))
                        value_4457 = _Cell(value_4456)
                        value_4458 = "medium"
                        value_4459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4458,))
                        value_4460 = _Cell(value_4459)
                        value_4461 = _Vector([value_4457, value_4460], 2)
                        local_t2p_l16748_8d45b43744_4461 = _roots.bind(_Cell(value_4461))
                    finally:
                        _roots.heap.poll()
                    value_4463 = _roots.keep(local_t2p_l16748_8d45b43744_4461)
                    value_4464 = _roots.keep(value_4463)
                value_4465 = _Cell(value_4464)
                _roots.operands[-1].append(value_4465)
                value_4466 = _Cell("productIcon")
                _roots.operands[-1].append(value_4466)
                value_4467 = _Cell(True)
                _roots.operands[-1].append(value_4467)
                value_4468 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4452, value_4454, value_4465, value_4466, value_4467)
                _roots.operands[-1].append(value_4468)
                value_4469 = _Cell(value_4468)
                _roots.operands[-1].append(value_4469)
                value_4470 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4441, value_4469)
            with _roots.heap.statement_context:
                value_4471 = state.global_packages_client_ui_primitives_src_icons__32e96fa558.get()
                _roots.operands[-1].append(value_4471)
                value_4472 = _Cell(value_4471)
                _roots.operands[-1].append(value_4472)
                value_4473 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4473)
                value_4474 = _Cell("productIcon")
                _roots.operands[-1].append(value_4474)
                value_4475 = _Cell(2.0)
                _roots.operands[-1].append(value_4475)
                value_4476 = _Cell("")
                _roots.operands[-1].append(value_4476)
                value_4477 = _Cell(True)
                _roots.operands[-1].append(value_4477)
                value_4478 = _Cell(True)
                _roots.operands[-1].append(value_4478)
                def value_4479():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4479()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4480 = _roots.keep(value_4479())
                value_4481 = _Cell(value_4480)
                _roots.operands[-1].append(value_4481)
                value_4482 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4473, value_4474, value_4475, value_4476, value_4477, value_4478, value_4481)
                _roots.operands[-1].append(value_4482)
                value_4483 = _Cell(value_4482)
                _roots.operands[-1].append(value_4483)
                value_4484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4484)
                value_4485 = _Cell(value_4484)
                _roots.operands[-1].append(value_4485)
                with _roots.heap.scope_context:
                    try:
                        value_4486 = "question-outline"
                        value_4487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4486,))
                        value_4488 = _Cell(value_4487)
                        value_4489 = "regular"
                        value_4490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4489,))
                        value_4491 = _Cell(value_4490)
                        value_4492 = _Vector([value_4488, value_4491], 2)
                        local_t2p_l16749_238c13a691_4492 = _roots.bind(_Cell(value_4492))
                    finally:
                        _roots.heap.poll()
                    value_4494 = _roots.keep(local_t2p_l16749_238c13a691_4492)
                    value_4495 = _roots.keep(value_4494)
                value_4496 = _Cell(value_4495)
                _roots.operands[-1].append(value_4496)
                value_4497 = _Cell("productIcon")
                _roots.operands[-1].append(value_4497)
                value_4498 = _Cell(True)
                _roots.operands[-1].append(value_4498)
                value_4499 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4483, value_4485, value_4496, value_4497, value_4498)
                _roots.operands[-1].append(value_4499)
                value_4500 = _Cell(value_4499)
                _roots.operands[-1].append(value_4500)
                value_4501 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4472, value_4500)
            with _roots.heap.statement_context:
                value_4502 = state.global_packages_client_ui_primitives_src_icons__367215f407.get()
                _roots.operands[-1].append(value_4502)
                value_4503 = _Cell(value_4502)
                _roots.operands[-1].append(value_4503)
                value_4504 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4504)
                value_4505 = _Cell("productIcon")
                _roots.operands[-1].append(value_4505)
                value_4506 = _Cell(2.0)
                _roots.operands[-1].append(value_4506)
                value_4507 = _Cell("")
                _roots.operands[-1].append(value_4507)
                value_4508 = _Cell(True)
                _roots.operands[-1].append(value_4508)
                value_4509 = _Cell(True)
                _roots.operands[-1].append(value_4509)
                def value_4510():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4510()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4511 = _roots.keep(value_4510())
                value_4512 = _Cell(value_4511)
                _roots.operands[-1].append(value_4512)
                value_4513 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4504, value_4505, value_4506, value_4507, value_4508, value_4509, value_4512)
                _roots.operands[-1].append(value_4513)
                value_4514 = _Cell(value_4513)
                _roots.operands[-1].append(value_4514)
                value_4515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4515)
                value_4516 = _Cell(value_4515)
                _roots.operands[-1].append(value_4516)
                with _roots.heap.scope_context:
                    try:
                        value_4517 = "question-outline"
                        value_4518 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4517,))
                        value_4519 = _Cell(value_4518)
                        value_4520 = "medium"
                        value_4521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4520,))
                        value_4522 = _Cell(value_4521)
                        value_4523 = _Vector([value_4519, value_4522], 2)
                        local_t2p_l16750_b91e25e34d_4523 = _roots.bind(_Cell(value_4523))
                    finally:
                        _roots.heap.poll()
                    value_4525 = _roots.keep(local_t2p_l16750_b91e25e34d_4523)
                    value_4526 = _roots.keep(value_4525)
                value_4527 = _Cell(value_4526)
                _roots.operands[-1].append(value_4527)
                value_4528 = _Cell("productIcon")
                _roots.operands[-1].append(value_4528)
                value_4529 = _Cell(True)
                _roots.operands[-1].append(value_4529)
                value_4530 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4514, value_4516, value_4527, value_4528, value_4529)
                _roots.operands[-1].append(value_4530)
                value_4531 = _Cell(value_4530)
                _roots.operands[-1].append(value_4531)
                value_4532 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4503, value_4531)
            with _roots.heap.statement_context:
                value_4533 = state.global_packages_client_ui_primitives_src_icons__51e3135f3e.get()
                _roots.operands[-1].append(value_4533)
                value_4534 = _Cell(value_4533)
                _roots.operands[-1].append(value_4534)
                value_4535 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4535)
                value_4536 = _Cell("productIcon")
                _roots.operands[-1].append(value_4536)
                value_4537 = _Cell(2.0)
                _roots.operands[-1].append(value_4537)
                value_4538 = _Cell("")
                _roots.operands[-1].append(value_4538)
                value_4539 = _Cell(True)
                _roots.operands[-1].append(value_4539)
                value_4540 = _Cell(True)
                _roots.operands[-1].append(value_4540)
                def value_4541():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4541()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4542 = _roots.keep(value_4541())
                value_4543 = _Cell(value_4542)
                _roots.operands[-1].append(value_4543)
                value_4544 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4535, value_4536, value_4537, value_4538, value_4539, value_4540, value_4543)
                _roots.operands[-1].append(value_4544)
                value_4545 = _Cell(value_4544)
                _roots.operands[-1].append(value_4545)
                value_4546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4546)
                value_4547 = _Cell(value_4546)
                _roots.operands[-1].append(value_4547)
                with _roots.heap.scope_context:
                    try:
                        value_4548 = "info-outline"
                        value_4549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4548,))
                        value_4550 = _Cell(value_4549)
                        value_4551 = "regular"
                        value_4552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4551,))
                        value_4553 = _Cell(value_4552)
                        value_4554 = _Vector([value_4550, value_4553], 2)
                        local_t2p_l16751_82efe85ff1_4554 = _roots.bind(_Cell(value_4554))
                    finally:
                        _roots.heap.poll()
                    value_4556 = _roots.keep(local_t2p_l16751_82efe85ff1_4554)
                    value_4557 = _roots.keep(value_4556)
                value_4558 = _Cell(value_4557)
                _roots.operands[-1].append(value_4558)
                value_4559 = _Cell("productIcon")
                _roots.operands[-1].append(value_4559)
                value_4560 = _Cell(True)
                _roots.operands[-1].append(value_4560)
                value_4561 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4545, value_4547, value_4558, value_4559, value_4560)
                _roots.operands[-1].append(value_4561)
                value_4562 = _Cell(value_4561)
                _roots.operands[-1].append(value_4562)
                value_4563 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4534, value_4562)
            with _roots.heap.statement_context:
                value_4564 = state.global_packages_client_ui_primitives_src_icons__ed6c0728ee.get()
                _roots.operands[-1].append(value_4564)
                value_4565 = _Cell(value_4564)
                _roots.operands[-1].append(value_4565)
                value_4566 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4566)
                value_4567 = _Cell("productIcon")
                _roots.operands[-1].append(value_4567)
                value_4568 = _Cell(2.0)
                _roots.operands[-1].append(value_4568)
                value_4569 = _Cell("")
                _roots.operands[-1].append(value_4569)
                value_4570 = _Cell(True)
                _roots.operands[-1].append(value_4570)
                value_4571 = _Cell(True)
                _roots.operands[-1].append(value_4571)
                def value_4572():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4572()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4573 = _roots.keep(value_4572())
                value_4574 = _Cell(value_4573)
                _roots.operands[-1].append(value_4574)
                value_4575 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4566, value_4567, value_4568, value_4569, value_4570, value_4571, value_4574)
                _roots.operands[-1].append(value_4575)
                value_4576 = _Cell(value_4575)
                _roots.operands[-1].append(value_4576)
                value_4577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4577)
                value_4578 = _Cell(value_4577)
                _roots.operands[-1].append(value_4578)
                with _roots.heap.scope_context:
                    try:
                        value_4579 = "info-outline"
                        value_4580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4579,))
                        value_4581 = _Cell(value_4580)
                        value_4582 = "medium"
                        value_4583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4582,))
                        value_4584 = _Cell(value_4583)
                        value_4585 = _Vector([value_4581, value_4584], 2)
                        local_t2p_l16752_db43df5f67_4585 = _roots.bind(_Cell(value_4585))
                    finally:
                        _roots.heap.poll()
                    value_4587 = _roots.keep(local_t2p_l16752_db43df5f67_4585)
                    value_4588 = _roots.keep(value_4587)
                value_4589 = _Cell(value_4588)
                _roots.operands[-1].append(value_4589)
                value_4590 = _Cell("productIcon")
                _roots.operands[-1].append(value_4590)
                value_4591 = _Cell(True)
                _roots.operands[-1].append(value_4591)
                value_4592 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4576, value_4578, value_4589, value_4590, value_4591)
                _roots.operands[-1].append(value_4592)
                value_4593 = _Cell(value_4592)
                _roots.operands[-1].append(value_4593)
                value_4594 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4565, value_4593)
            with _roots.heap.statement_context:
                value_4595 = state.global_packages_client_ui_primitives_src_icons__21e20b61dc.get()
                _roots.operands[-1].append(value_4595)
                value_4596 = _Cell(value_4595)
                _roots.operands[-1].append(value_4596)
                value_4597 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4597)
                value_4598 = _Cell("productIcon")
                _roots.operands[-1].append(value_4598)
                value_4599 = _Cell(2.0)
                _roots.operands[-1].append(value_4599)
                value_4600 = _Cell("")
                _roots.operands[-1].append(value_4600)
                value_4601 = _Cell(True)
                _roots.operands[-1].append(value_4601)
                value_4602 = _Cell(True)
                _roots.operands[-1].append(value_4602)
                def value_4603():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4603()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4604 = _roots.keep(value_4603())
                value_4605 = _Cell(value_4604)
                _roots.operands[-1].append(value_4605)
                value_4606 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4597, value_4598, value_4599, value_4600, value_4601, value_4602, value_4605)
                _roots.operands[-1].append(value_4606)
                value_4607 = _Cell(value_4606)
                _roots.operands[-1].append(value_4607)
                value_4608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4608)
                value_4609 = _Cell(value_4608)
                _roots.operands[-1].append(value_4609)
                with _roots.heap.scope_context:
                    try:
                        value_4610 = "plugin-pinwheel-outline"
                        value_4611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4610,))
                        value_4612 = _Cell(value_4611)
                        value_4613 = "regular"
                        value_4614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4613,))
                        value_4615 = _Cell(value_4614)
                        value_4616 = _Vector([value_4612, value_4615], 2)
                        local_t2p_l16753_7336053b68_4616 = _roots.bind(_Cell(value_4616))
                    finally:
                        _roots.heap.poll()
                    value_4618 = _roots.keep(local_t2p_l16753_7336053b68_4616)
                    value_4619 = _roots.keep(value_4618)
                value_4620 = _Cell(value_4619)
                _roots.operands[-1].append(value_4620)
                value_4621 = _Cell("productIcon")
                _roots.operands[-1].append(value_4621)
                value_4622 = _Cell(True)
                _roots.operands[-1].append(value_4622)
                value_4623 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4607, value_4609, value_4620, value_4621, value_4622)
                _roots.operands[-1].append(value_4623)
                value_4624 = _Cell(value_4623)
                _roots.operands[-1].append(value_4624)
                value_4625 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4596, value_4624)
            with _roots.heap.statement_context:
                value_4626 = state.global_packages_client_ui_primitives_src_icons__0062b088d4.get()
                _roots.operands[-1].append(value_4626)
                value_4627 = _Cell(value_4626)
                _roots.operands[-1].append(value_4627)
                value_4628 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4628)
                value_4629 = _Cell("productIcon")
                _roots.operands[-1].append(value_4629)
                value_4630 = _Cell(2.0)
                _roots.operands[-1].append(value_4630)
                value_4631 = _Cell("")
                _roots.operands[-1].append(value_4631)
                value_4632 = _Cell(True)
                _roots.operands[-1].append(value_4632)
                value_4633 = _Cell(True)
                _roots.operands[-1].append(value_4633)
                def value_4634():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4634()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4635 = _roots.keep(value_4634())
                value_4636 = _Cell(value_4635)
                _roots.operands[-1].append(value_4636)
                value_4637 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4628, value_4629, value_4630, value_4631, value_4632, value_4633, value_4636)
                _roots.operands[-1].append(value_4637)
                value_4638 = _Cell(value_4637)
                _roots.operands[-1].append(value_4638)
                value_4639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4639)
                value_4640 = _Cell(value_4639)
                _roots.operands[-1].append(value_4640)
                with _roots.heap.scope_context:
                    try:
                        value_4641 = "plugin-pinwheel-outline"
                        value_4642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4641,))
                        value_4643 = _Cell(value_4642)
                        value_4644 = "medium"
                        value_4645 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4644,))
                        value_4646 = _Cell(value_4645)
                        value_4647 = _Vector([value_4643, value_4646], 2)
                        local_t2p_l16754_2da864e225_4647 = _roots.bind(_Cell(value_4647))
                    finally:
                        _roots.heap.poll()
                    value_4649 = _roots.keep(local_t2p_l16754_2da864e225_4647)
                    value_4650 = _roots.keep(value_4649)
                value_4651 = _Cell(value_4650)
                _roots.operands[-1].append(value_4651)
                value_4652 = _Cell("productIcon")
                _roots.operands[-1].append(value_4652)
                value_4653 = _Cell(True)
                _roots.operands[-1].append(value_4653)
                value_4654 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4638, value_4640, value_4651, value_4652, value_4653)
                _roots.operands[-1].append(value_4654)
                value_4655 = _Cell(value_4654)
                _roots.operands[-1].append(value_4655)
                value_4656 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4627, value_4655)
            with _roots.heap.statement_context:
                value_4657 = state.global_packages_client_ui_primitives_src_icons__0ca84e55eb.get()
                _roots.operands[-1].append(value_4657)
                value_4658 = _Cell(value_4657)
                _roots.operands[-1].append(value_4658)
                value_4659 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4659)
                value_4660 = _Cell("productIcon")
                _roots.operands[-1].append(value_4660)
                value_4661 = _Cell(2.0)
                _roots.operands[-1].append(value_4661)
                value_4662 = _Cell("")
                _roots.operands[-1].append(value_4662)
                value_4663 = _Cell(True)
                _roots.operands[-1].append(value_4663)
                value_4664 = _Cell(True)
                _roots.operands[-1].append(value_4664)
                def value_4665():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4665()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4666 = _roots.keep(value_4665())
                value_4667 = _Cell(value_4666)
                _roots.operands[-1].append(value_4667)
                value_4668 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4659, value_4660, value_4661, value_4662, value_4663, value_4664, value_4667)
                _roots.operands[-1].append(value_4668)
                value_4669 = _Cell(value_4668)
                _roots.operands[-1].append(value_4669)
                value_4670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4670)
                value_4671 = _Cell(value_4670)
                _roots.operands[-1].append(value_4671)
                with _roots.heap.scope_context:
                    try:
                        value_4672 = "alarm-clock-outline"
                        value_4673 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4672,))
                        value_4674 = _Cell(value_4673)
                        value_4675 = "regular"
                        value_4676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4675,))
                        value_4677 = _Cell(value_4676)
                        value_4678 = _Vector([value_4674, value_4677], 2)
                        local_t2p_l16755_9779392d6b_4678 = _roots.bind(_Cell(value_4678))
                    finally:
                        _roots.heap.poll()
                    value_4680 = _roots.keep(local_t2p_l16755_9779392d6b_4678)
                    value_4681 = _roots.keep(value_4680)
                value_4682 = _Cell(value_4681)
                _roots.operands[-1].append(value_4682)
                value_4683 = _Cell("productIcon")
                _roots.operands[-1].append(value_4683)
                value_4684 = _Cell(True)
                _roots.operands[-1].append(value_4684)
                value_4685 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4669, value_4671, value_4682, value_4683, value_4684)
                _roots.operands[-1].append(value_4685)
                value_4686 = _Cell(value_4685)
                _roots.operands[-1].append(value_4686)
                value_4687 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4658, value_4686)
            with _roots.heap.statement_context:
                value_4688 = state.global_packages_client_ui_primitives_src_icons__3264b16417.get()
                _roots.operands[-1].append(value_4688)
                value_4689 = _Cell(value_4688)
                _roots.operands[-1].append(value_4689)
                value_4690 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4690)
                value_4691 = _Cell("productIcon")
                _roots.operands[-1].append(value_4691)
                value_4692 = _Cell(2.0)
                _roots.operands[-1].append(value_4692)
                value_4693 = _Cell("")
                _roots.operands[-1].append(value_4693)
                value_4694 = _Cell(True)
                _roots.operands[-1].append(value_4694)
                value_4695 = _Cell(True)
                _roots.operands[-1].append(value_4695)
                def value_4696():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4696()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4697 = _roots.keep(value_4696())
                value_4698 = _Cell(value_4697)
                _roots.operands[-1].append(value_4698)
                value_4699 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4690, value_4691, value_4692, value_4693, value_4694, value_4695, value_4698)
                _roots.operands[-1].append(value_4699)
                value_4700 = _Cell(value_4699)
                _roots.operands[-1].append(value_4700)
                value_4701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4701)
                value_4702 = _Cell(value_4701)
                _roots.operands[-1].append(value_4702)
                with _roots.heap.scope_context:
                    try:
                        value_4703 = "alarm-clock-outline"
                        value_4704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4703,))
                        value_4705 = _Cell(value_4704)
                        value_4706 = "medium"
                        value_4707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4706,))
                        value_4708 = _Cell(value_4707)
                        value_4709 = _Vector([value_4705, value_4708], 2)
                        local_t2p_l16756_d45b3ce876_4709 = _roots.bind(_Cell(value_4709))
                    finally:
                        _roots.heap.poll()
                    value_4711 = _roots.keep(local_t2p_l16756_d45b3ce876_4709)
                    value_4712 = _roots.keep(value_4711)
                value_4713 = _Cell(value_4712)
                _roots.operands[-1].append(value_4713)
                value_4714 = _Cell("productIcon")
                _roots.operands[-1].append(value_4714)
                value_4715 = _Cell(True)
                _roots.operands[-1].append(value_4715)
                value_4716 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4700, value_4702, value_4713, value_4714, value_4715)
                _roots.operands[-1].append(value_4716)
                value_4717 = _Cell(value_4716)
                _roots.operands[-1].append(value_4717)
                value_4718 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4689, value_4717)
            with _roots.heap.statement_context:
                value_4719 = state.global_packages_client_ui_primitives_src_icons__a4148431fe.get()
                _roots.operands[-1].append(value_4719)
                value_4720 = _Cell(value_4719)
                _roots.operands[-1].append(value_4720)
                value_4721 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4721)
                value_4722 = _Cell("productIcon")
                _roots.operands[-1].append(value_4722)
                value_4723 = _Cell(2.0)
                _roots.operands[-1].append(value_4723)
                value_4724 = _Cell("")
                _roots.operands[-1].append(value_4724)
                value_4725 = _Cell(True)
                _roots.operands[-1].append(value_4725)
                value_4726 = _Cell(True)
                _roots.operands[-1].append(value_4726)
                def value_4727():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4727()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4728 = _roots.keep(value_4727())
                value_4729 = _Cell(value_4728)
                _roots.operands[-1].append(value_4729)
                value_4730 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4721, value_4722, value_4723, value_4724, value_4725, value_4726, value_4729)
                _roots.operands[-1].append(value_4730)
                value_4731 = _Cell(value_4730)
                _roots.operands[-1].append(value_4731)
                value_4732 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4732)
                value_4733 = _Cell(value_4732)
                _roots.operands[-1].append(value_4733)
                with _roots.heap.scope_context:
                    try:
                        value_4734 = "archive-outline"
                        value_4735 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4734,))
                        value_4736 = _Cell(value_4735)
                        value_4737 = "regular"
                        value_4738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4737,))
                        value_4739 = _Cell(value_4738)
                        value_4740 = _Vector([value_4736, value_4739], 2)
                        local_t2p_l16757_ac45269457_4740 = _roots.bind(_Cell(value_4740))
                    finally:
                        _roots.heap.poll()
                    value_4742 = _roots.keep(local_t2p_l16757_ac45269457_4740)
                    value_4743 = _roots.keep(value_4742)
                value_4744 = _Cell(value_4743)
                _roots.operands[-1].append(value_4744)
                value_4745 = _Cell("productIcon")
                _roots.operands[-1].append(value_4745)
                value_4746 = _Cell(True)
                _roots.operands[-1].append(value_4746)
                value_4747 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4731, value_4733, value_4744, value_4745, value_4746)
                _roots.operands[-1].append(value_4747)
                value_4748 = _Cell(value_4747)
                _roots.operands[-1].append(value_4748)
                value_4749 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4720, value_4748)
            with _roots.heap.statement_context:
                value_4750 = state.global_packages_client_ui_primitives_src_icons__d915bfe906.get()
                _roots.operands[-1].append(value_4750)
                value_4751 = _Cell(value_4750)
                _roots.operands[-1].append(value_4751)
                value_4752 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4752)
                value_4753 = _Cell("productIcon")
                _roots.operands[-1].append(value_4753)
                value_4754 = _Cell(2.0)
                _roots.operands[-1].append(value_4754)
                value_4755 = _Cell("")
                _roots.operands[-1].append(value_4755)
                value_4756 = _Cell(True)
                _roots.operands[-1].append(value_4756)
                value_4757 = _Cell(True)
                _roots.operands[-1].append(value_4757)
                def value_4758():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4758()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4759 = _roots.keep(value_4758())
                value_4760 = _Cell(value_4759)
                _roots.operands[-1].append(value_4760)
                value_4761 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4752, value_4753, value_4754, value_4755, value_4756, value_4757, value_4760)
                _roots.operands[-1].append(value_4761)
                value_4762 = _Cell(value_4761)
                _roots.operands[-1].append(value_4762)
                value_4763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4763)
                value_4764 = _Cell(value_4763)
                _roots.operands[-1].append(value_4764)
                with _roots.heap.scope_context:
                    try:
                        value_4765 = "archive-outline"
                        value_4766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4765,))
                        value_4767 = _Cell(value_4766)
                        value_4768 = "medium"
                        value_4769 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4768,))
                        value_4770 = _Cell(value_4769)
                        value_4771 = _Vector([value_4767, value_4770], 2)
                        local_t2p_l16758_e667936f93_4771 = _roots.bind(_Cell(value_4771))
                    finally:
                        _roots.heap.poll()
                    value_4773 = _roots.keep(local_t2p_l16758_e667936f93_4771)
                    value_4774 = _roots.keep(value_4773)
                value_4775 = _Cell(value_4774)
                _roots.operands[-1].append(value_4775)
                value_4776 = _Cell("productIcon")
                _roots.operands[-1].append(value_4776)
                value_4777 = _Cell(True)
                _roots.operands[-1].append(value_4777)
                value_4778 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4762, value_4764, value_4775, value_4776, value_4777)
                _roots.operands[-1].append(value_4778)
                value_4779 = _Cell(value_4778)
                _roots.operands[-1].append(value_4779)
                value_4780 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4751, value_4779)
            with _roots.heap.statement_context:
                value_4781 = state.global_packages_client_ui_primitives_src_icons__f60ef7dc8c.get()
                _roots.operands[-1].append(value_4781)
                value_4782 = _Cell(value_4781)
                _roots.operands[-1].append(value_4782)
                value_4783 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4783)
                value_4784 = _Cell("productIcon")
                _roots.operands[-1].append(value_4784)
                value_4785 = _Cell(2.0)
                _roots.operands[-1].append(value_4785)
                value_4786 = _Cell("")
                _roots.operands[-1].append(value_4786)
                value_4787 = _Cell(True)
                _roots.operands[-1].append(value_4787)
                value_4788 = _Cell(True)
                _roots.operands[-1].append(value_4788)
                def value_4789():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4789()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4790 = _roots.keep(value_4789())
                value_4791 = _Cell(value_4790)
                _roots.operands[-1].append(value_4791)
                value_4792 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4783, value_4784, value_4785, value_4786, value_4787, value_4788, value_4791)
                _roots.operands[-1].append(value_4792)
                value_4793 = _Cell(value_4792)
                _roots.operands[-1].append(value_4793)
                value_4794 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4794)
                value_4795 = _Cell(value_4794)
                _roots.operands[-1].append(value_4795)
                with _roots.heap.scope_context:
                    try:
                        value_4796 = "wrap-lines-outline"
                        value_4797 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4796,))
                        value_4798 = _Cell(value_4797)
                        value_4799 = "regular"
                        value_4800 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4799,))
                        value_4801 = _Cell(value_4800)
                        value_4802 = _Vector([value_4798, value_4801], 2)
                        local_t2p_l16759_07c29324a3_4802 = _roots.bind(_Cell(value_4802))
                    finally:
                        _roots.heap.poll()
                    value_4804 = _roots.keep(local_t2p_l16759_07c29324a3_4802)
                    value_4805 = _roots.keep(value_4804)
                value_4806 = _Cell(value_4805)
                _roots.operands[-1].append(value_4806)
                value_4807 = _Cell("productIcon")
                _roots.operands[-1].append(value_4807)
                value_4808 = _Cell(True)
                _roots.operands[-1].append(value_4808)
                value_4809 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4793, value_4795, value_4806, value_4807, value_4808)
                _roots.operands[-1].append(value_4809)
                value_4810 = _Cell(value_4809)
                _roots.operands[-1].append(value_4810)
                value_4811 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4782, value_4810)
            with _roots.heap.statement_context:
                value_4812 = state.global_packages_client_ui_primitives_src_icons__4a007072a2.get()
                _roots.operands[-1].append(value_4812)
                value_4813 = _Cell(value_4812)
                _roots.operands[-1].append(value_4813)
                value_4814 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4814)
                value_4815 = _Cell("productIcon")
                _roots.operands[-1].append(value_4815)
                value_4816 = _Cell(2.0)
                _roots.operands[-1].append(value_4816)
                value_4817 = _Cell("")
                _roots.operands[-1].append(value_4817)
                value_4818 = _Cell(True)
                _roots.operands[-1].append(value_4818)
                value_4819 = _Cell(True)
                _roots.operands[-1].append(value_4819)
                def value_4820():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4820()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4821 = _roots.keep(value_4820())
                value_4822 = _Cell(value_4821)
                _roots.operands[-1].append(value_4822)
                value_4823 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4814, value_4815, value_4816, value_4817, value_4818, value_4819, value_4822)
                _roots.operands[-1].append(value_4823)
                value_4824 = _Cell(value_4823)
                _roots.operands[-1].append(value_4824)
                value_4825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4825)
                value_4826 = _Cell(value_4825)
                _roots.operands[-1].append(value_4826)
                with _roots.heap.scope_context:
                    try:
                        value_4827 = "wrap-lines-outline"
                        value_4828 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4827,))
                        value_4829 = _Cell(value_4828)
                        value_4830 = "medium"
                        value_4831 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4830,))
                        value_4832 = _Cell(value_4831)
                        value_4833 = _Vector([value_4829, value_4832], 2)
                        local_t2p_l16760_beeb41b4a0_4833 = _roots.bind(_Cell(value_4833))
                    finally:
                        _roots.heap.poll()
                    value_4835 = _roots.keep(local_t2p_l16760_beeb41b4a0_4833)
                    value_4836 = _roots.keep(value_4835)
                value_4837 = _Cell(value_4836)
                _roots.operands[-1].append(value_4837)
                value_4838 = _Cell("productIcon")
                _roots.operands[-1].append(value_4838)
                value_4839 = _Cell(True)
                _roots.operands[-1].append(value_4839)
                value_4840 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4824, value_4826, value_4837, value_4838, value_4839)
                _roots.operands[-1].append(value_4840)
                value_4841 = _Cell(value_4840)
                _roots.operands[-1].append(value_4841)
                value_4842 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4813, value_4841)
            with _roots.heap.statement_context:
                value_4843 = state.global_packages_client_ui_primitives_src_icons__8709c435b6.get()
                _roots.operands[-1].append(value_4843)
                value_4844 = _Cell(value_4843)
                _roots.operands[-1].append(value_4844)
                value_4845 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4845)
                value_4846 = _Cell("productIcon")
                _roots.operands[-1].append(value_4846)
                value_4847 = _Cell(2.0)
                _roots.operands[-1].append(value_4847)
                value_4848 = _Cell("")
                _roots.operands[-1].append(value_4848)
                value_4849 = _Cell(True)
                _roots.operands[-1].append(value_4849)
                value_4850 = _Cell(True)
                _roots.operands[-1].append(value_4850)
                def value_4851():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4851()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4852 = _roots.keep(value_4851())
                value_4853 = _Cell(value_4852)
                _roots.operands[-1].append(value_4853)
                value_4854 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4845, value_4846, value_4847, value_4848, value_4849, value_4850, value_4853)
                _roots.operands[-1].append(value_4854)
                value_4855 = _Cell(value_4854)
                _roots.operands[-1].append(value_4855)
                value_4856 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4856)
                value_4857 = _Cell(value_4856)
                _roots.operands[-1].append(value_4857)
                with _roots.heap.scope_context:
                    try:
                        value_4858 = "nowrap-fill"
                        value_4859 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4858,))
                        value_4860 = _Cell(value_4859)
                        value_4861 = "regular"
                        value_4862 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4861,))
                        value_4863 = _Cell(value_4862)
                        value_4864 = _Vector([value_4860, value_4863], 2)
                        local_t2p_l16761_c73bd217b6_4864 = _roots.bind(_Cell(value_4864))
                    finally:
                        _roots.heap.poll()
                    value_4866 = _roots.keep(local_t2p_l16761_c73bd217b6_4864)
                    value_4867 = _roots.keep(value_4866)
                value_4868 = _Cell(value_4867)
                _roots.operands[-1].append(value_4868)
                value_4869 = _Cell("productIcon")
                _roots.operands[-1].append(value_4869)
                value_4870 = _Cell(True)
                _roots.operands[-1].append(value_4870)
                value_4871 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4855, value_4857, value_4868, value_4869, value_4870)
                _roots.operands[-1].append(value_4871)
                value_4872 = _Cell(value_4871)
                _roots.operands[-1].append(value_4872)
                value_4873 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4844, value_4872)
            with _roots.heap.statement_context:
                value_4874 = state.global_packages_client_ui_primitives_src_icons__fe84a5cc35.get()
                _roots.operands[-1].append(value_4874)
                value_4875 = _Cell(value_4874)
                _roots.operands[-1].append(value_4875)
                value_4876 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4876)
                value_4877 = _Cell("productIcon")
                _roots.operands[-1].append(value_4877)
                value_4878 = _Cell(2.0)
                _roots.operands[-1].append(value_4878)
                value_4879 = _Cell("")
                _roots.operands[-1].append(value_4879)
                value_4880 = _Cell(True)
                _roots.operands[-1].append(value_4880)
                value_4881 = _Cell(True)
                _roots.operands[-1].append(value_4881)
                def value_4882():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4882()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4883 = _roots.keep(value_4882())
                value_4884 = _Cell(value_4883)
                _roots.operands[-1].append(value_4884)
                value_4885 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4876, value_4877, value_4878, value_4879, value_4880, value_4881, value_4884)
                _roots.operands[-1].append(value_4885)
                value_4886 = _Cell(value_4885)
                _roots.operands[-1].append(value_4886)
                value_4887 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4887)
                value_4888 = _Cell(value_4887)
                _roots.operands[-1].append(value_4888)
                with _roots.heap.scope_context:
                    try:
                        value_4889 = "nowrap-fill"
                        value_4890 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4889,))
                        value_4891 = _Cell(value_4890)
                        value_4892 = "medium"
                        value_4893 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4892,))
                        value_4894 = _Cell(value_4893)
                        value_4895 = _Vector([value_4891, value_4894], 2)
                        local_t2p_l16762_d84e4c2106_4895 = _roots.bind(_Cell(value_4895))
                    finally:
                        _roots.heap.poll()
                    value_4897 = _roots.keep(local_t2p_l16762_d84e4c2106_4895)
                    value_4898 = _roots.keep(value_4897)
                value_4899 = _Cell(value_4898)
                _roots.operands[-1].append(value_4899)
                value_4900 = _Cell("productIcon")
                _roots.operands[-1].append(value_4900)
                value_4901 = _Cell(True)
                _roots.operands[-1].append(value_4901)
                value_4902 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4886, value_4888, value_4899, value_4900, value_4901)
                _roots.operands[-1].append(value_4902)
                value_4903 = _Cell(value_4902)
                _roots.operands[-1].append(value_4903)
                value_4904 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4875, value_4903)
            with _roots.heap.statement_context:
                value_4905 = state.global_packages_client_ui_primitives_src_icons__ffee7ef0d4.get()
                _roots.operands[-1].append(value_4905)
                value_4906 = _Cell(value_4905)
                _roots.operands[-1].append(value_4906)
                value_4907 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4907)
                value_4908 = _Cell("productIcon")
                _roots.operands[-1].append(value_4908)
                value_4909 = _Cell(2.0)
                _roots.operands[-1].append(value_4909)
                value_4910 = _Cell("")
                _roots.operands[-1].append(value_4910)
                value_4911 = _Cell(True)
                _roots.operands[-1].append(value_4911)
                value_4912 = _Cell(True)
                _roots.operands[-1].append(value_4912)
                def value_4913():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4913()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4914 = _roots.keep(value_4913())
                value_4915 = _Cell(value_4914)
                _roots.operands[-1].append(value_4915)
                value_4916 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4907, value_4908, value_4909, value_4910, value_4911, value_4912, value_4915)
                _roots.operands[-1].append(value_4916)
                value_4917 = _Cell(value_4916)
                _roots.operands[-1].append(value_4917)
                value_4918 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4918)
                value_4919 = _Cell(value_4918)
                _roots.operands[-1].append(value_4919)
                with _roots.heap.scope_context:
                    try:
                        value_4920 = "wrap-fill"
                        value_4921 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4920,))
                        value_4922 = _Cell(value_4921)
                        value_4923 = "regular"
                        value_4924 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4923,))
                        value_4925 = _Cell(value_4924)
                        value_4926 = _Vector([value_4922, value_4925], 2)
                        local_t2p_l16763_eaf088e1e8_4926 = _roots.bind(_Cell(value_4926))
                    finally:
                        _roots.heap.poll()
                    value_4928 = _roots.keep(local_t2p_l16763_eaf088e1e8_4926)
                    value_4929 = _roots.keep(value_4928)
                value_4930 = _Cell(value_4929)
                _roots.operands[-1].append(value_4930)
                value_4931 = _Cell("productIcon")
                _roots.operands[-1].append(value_4931)
                value_4932 = _Cell(True)
                _roots.operands[-1].append(value_4932)
                value_4933 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4917, value_4919, value_4930, value_4931, value_4932)
                _roots.operands[-1].append(value_4933)
                value_4934 = _Cell(value_4933)
                _roots.operands[-1].append(value_4934)
                value_4935 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4906, value_4934)
            with _roots.heap.statement_context:
                value_4936 = state.global_packages_client_ui_primitives_src_icons__e4b77c46fd.get()
                _roots.operands[-1].append(value_4936)
                value_4937 = _Cell(value_4936)
                _roots.operands[-1].append(value_4937)
                value_4938 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4938)
                value_4939 = _Cell("productIcon")
                _roots.operands[-1].append(value_4939)
                value_4940 = _Cell(2.0)
                _roots.operands[-1].append(value_4940)
                value_4941 = _Cell("")
                _roots.operands[-1].append(value_4941)
                value_4942 = _Cell(True)
                _roots.operands[-1].append(value_4942)
                value_4943 = _Cell(True)
                _roots.operands[-1].append(value_4943)
                def value_4944():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4944()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4945 = _roots.keep(value_4944())
                value_4946 = _Cell(value_4945)
                _roots.operands[-1].append(value_4946)
                value_4947 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4938, value_4939, value_4940, value_4941, value_4942, value_4943, value_4946)
                _roots.operands[-1].append(value_4947)
                value_4948 = _Cell(value_4947)
                _roots.operands[-1].append(value_4948)
                value_4949 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4949)
                value_4950 = _Cell(value_4949)
                _roots.operands[-1].append(value_4950)
                with _roots.heap.scope_context:
                    try:
                        value_4951 = "wrap-fill"
                        value_4952 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4951,))
                        value_4953 = _Cell(value_4952)
                        value_4954 = "medium"
                        value_4955 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4954,))
                        value_4956 = _Cell(value_4955)
                        value_4957 = _Vector([value_4953, value_4956], 2)
                        local_t2p_l16764_a6df58cf22_4957 = _roots.bind(_Cell(value_4957))
                    finally:
                        _roots.heap.poll()
                    value_4959 = _roots.keep(local_t2p_l16764_a6df58cf22_4957)
                    value_4960 = _roots.keep(value_4959)
                value_4961 = _Cell(value_4960)
                _roots.operands[-1].append(value_4961)
                value_4962 = _Cell("productIcon")
                _roots.operands[-1].append(value_4962)
                value_4963 = _Cell(True)
                _roots.operands[-1].append(value_4963)
                value_4964 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4948, value_4950, value_4961, value_4962, value_4963)
                _roots.operands[-1].append(value_4964)
                value_4965 = _Cell(value_4964)
                _roots.operands[-1].append(value_4965)
                value_4966 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4937, value_4965)
            with _roots.heap.statement_context:
                value_4967 = state.global_packages_client_ui_primitives_src_icons__746224ff8d.get()
                _roots.operands[-1].append(value_4967)
                value_4968 = _Cell(value_4967)
                _roots.operands[-1].append(value_4968)
                value_4969 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_4969)
                value_4970 = _Cell("productIcon")
                _roots.operands[-1].append(value_4970)
                value_4971 = _Cell(2.0)
                _roots.operands[-1].append(value_4971)
                value_4972 = _Cell("")
                _roots.operands[-1].append(value_4972)
                value_4973 = _Cell(True)
                _roots.operands[-1].append(value_4973)
                value_4974 = _Cell(True)
                _roots.operands[-1].append(value_4974)
                def value_4975():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_4975()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_4976 = _roots.keep(value_4975())
                value_4977 = _Cell(value_4976)
                _roots.operands[-1].append(value_4977)
                value_4978 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_4969, value_4970, value_4971, value_4972, value_4973, value_4974, value_4977)
                _roots.operands[-1].append(value_4978)
                value_4979 = _Cell(value_4978)
                _roots.operands[-1].append(value_4979)
                value_4980 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4980)
                value_4981 = _Cell(value_4980)
                _roots.operands[-1].append(value_4981)
                with _roots.heap.scope_context:
                    try:
                        value_4982 = "compare-split-outline"
                        value_4983 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4982,))
                        value_4984 = _Cell(value_4983)
                        value_4985 = "regular"
                        value_4986 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4985,))
                        value_4987 = _Cell(value_4986)
                        value_4988 = _Vector([value_4984, value_4987], 2)
                        local_t2p_l16765_891042f1fc_4988 = _roots.bind(_Cell(value_4988))
                    finally:
                        _roots.heap.poll()
                    value_4990 = _roots.keep(local_t2p_l16765_891042f1fc_4988)
                    value_4991 = _roots.keep(value_4990)
                value_4992 = _Cell(value_4991)
                _roots.operands[-1].append(value_4992)
                value_4993 = _Cell("productIcon")
                _roots.operands[-1].append(value_4993)
                value_4994 = _Cell(True)
                _roots.operands[-1].append(value_4994)
                value_4995 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_4979, value_4981, value_4992, value_4993, value_4994)
                _roots.operands[-1].append(value_4995)
                value_4996 = _Cell(value_4995)
                _roots.operands[-1].append(value_4996)
                value_4997 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4968, value_4996)
            with _roots.heap.statement_context:
                value_4998 = state.global_packages_client_ui_primitives_src_icons__8c37d69832.get()
                _roots.operands[-1].append(value_4998)
                value_4999 = _Cell(value_4998)
                _roots.operands[-1].append(value_4999)
                value_5000 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5000)
                value_5001 = _Cell("productIcon")
                _roots.operands[-1].append(value_5001)
                value_5002 = _Cell(2.0)
                _roots.operands[-1].append(value_5002)
                value_5003 = _Cell("")
                _roots.operands[-1].append(value_5003)
                value_5004 = _Cell(True)
                _roots.operands[-1].append(value_5004)
                value_5005 = _Cell(True)
                _roots.operands[-1].append(value_5005)
                def value_5006():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5006()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5007 = _roots.keep(value_5006())
                value_5008 = _Cell(value_5007)
                _roots.operands[-1].append(value_5008)
                value_5009 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5000, value_5001, value_5002, value_5003, value_5004, value_5005, value_5008)
                _roots.operands[-1].append(value_5009)
                value_5010 = _Cell(value_5009)
                _roots.operands[-1].append(value_5010)
                value_5011 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5011)
                value_5012 = _Cell(value_5011)
                _roots.operands[-1].append(value_5012)
                with _roots.heap.scope_context:
                    try:
                        value_5013 = "compare-split-outline"
                        value_5014 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5013,))
                        value_5015 = _Cell(value_5014)
                        value_5016 = "medium"
                        value_5017 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5016,))
                        value_5018 = _Cell(value_5017)
                        value_5019 = _Vector([value_5015, value_5018], 2)
                        local_t2p_l16766_d071f48ef0_5019 = _roots.bind(_Cell(value_5019))
                    finally:
                        _roots.heap.poll()
                    value_5021 = _roots.keep(local_t2p_l16766_d071f48ef0_5019)
                    value_5022 = _roots.keep(value_5021)
                value_5023 = _Cell(value_5022)
                _roots.operands[-1].append(value_5023)
                value_5024 = _Cell("productIcon")
                _roots.operands[-1].append(value_5024)
                value_5025 = _Cell(True)
                _roots.operands[-1].append(value_5025)
                value_5026 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5010, value_5012, value_5023, value_5024, value_5025)
                _roots.operands[-1].append(value_5026)
                value_5027 = _Cell(value_5026)
                _roots.operands[-1].append(value_5027)
                value_5028 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_4999, value_5027)
            with _roots.heap.statement_context:
                value_5029 = state.global_packages_client_ui_primitives_src_icons__54ed7ebdd0.get()
                _roots.operands[-1].append(value_5029)
                value_5030 = _Cell(value_5029)
                _roots.operands[-1].append(value_5030)
                value_5031 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5031)
                value_5032 = _Cell("productIcon")
                _roots.operands[-1].append(value_5032)
                value_5033 = _Cell(2.0)
                _roots.operands[-1].append(value_5033)
                value_5034 = _Cell("")
                _roots.operands[-1].append(value_5034)
                value_5035 = _Cell(True)
                _roots.operands[-1].append(value_5035)
                value_5036 = _Cell(True)
                _roots.operands[-1].append(value_5036)
                def value_5037():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5037()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5038 = _roots.keep(value_5037())
                value_5039 = _Cell(value_5038)
                _roots.operands[-1].append(value_5039)
                value_5040 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5031, value_5032, value_5033, value_5034, value_5035, value_5036, value_5039)
                _roots.operands[-1].append(value_5040)
                value_5041 = _Cell(value_5040)
                _roots.operands[-1].append(value_5041)
                value_5042 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5042)
                value_5043 = _Cell(value_5042)
                _roots.operands[-1].append(value_5043)
                with _roots.heap.scope_context:
                    try:
                        value_5044 = "plan-outline"
                        value_5045 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5044,))
                        value_5046 = _Cell(value_5045)
                        value_5047 = "regular"
                        value_5048 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5047,))
                        value_5049 = _Cell(value_5048)
                        value_5050 = _Vector([value_5046, value_5049], 2)
                        local_t2p_l16767_c0d3b24d6e_5050 = _roots.bind(_Cell(value_5050))
                    finally:
                        _roots.heap.poll()
                    value_5052 = _roots.keep(local_t2p_l16767_c0d3b24d6e_5050)
                    value_5053 = _roots.keep(value_5052)
                value_5054 = _Cell(value_5053)
                _roots.operands[-1].append(value_5054)
                value_5055 = _Cell("productIcon")
                _roots.operands[-1].append(value_5055)
                value_5056 = _Cell(True)
                _roots.operands[-1].append(value_5056)
                value_5057 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5041, value_5043, value_5054, value_5055, value_5056)
                _roots.operands[-1].append(value_5057)
                value_5058 = _Cell(value_5057)
                _roots.operands[-1].append(value_5058)
                value_5059 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5030, value_5058)
            with _roots.heap.statement_context:
                value_5060 = state.global_packages_client_ui_primitives_src_icons__56620cdefb.get()
                _roots.operands[-1].append(value_5060)
                value_5061 = _Cell(value_5060)
                _roots.operands[-1].append(value_5061)
                value_5062 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5062)
                value_5063 = _Cell("productIcon")
                _roots.operands[-1].append(value_5063)
                value_5064 = _Cell(2.0)
                _roots.operands[-1].append(value_5064)
                value_5065 = _Cell("")
                _roots.operands[-1].append(value_5065)
                value_5066 = _Cell(True)
                _roots.operands[-1].append(value_5066)
                value_5067 = _Cell(True)
                _roots.operands[-1].append(value_5067)
                def value_5068():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5068()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5069 = _roots.keep(value_5068())
                value_5070 = _Cell(value_5069)
                _roots.operands[-1].append(value_5070)
                value_5071 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5062, value_5063, value_5064, value_5065, value_5066, value_5067, value_5070)
                _roots.operands[-1].append(value_5071)
                value_5072 = _Cell(value_5071)
                _roots.operands[-1].append(value_5072)
                value_5073 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5073)
                value_5074 = _Cell(value_5073)
                _roots.operands[-1].append(value_5074)
                with _roots.heap.scope_context:
                    try:
                        value_5075 = "plan-outline"
                        value_5076 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5075,))
                        value_5077 = _Cell(value_5076)
                        value_5078 = "medium"
                        value_5079 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5078,))
                        value_5080 = _Cell(value_5079)
                        value_5081 = _Vector([value_5077, value_5080], 2)
                        local_t2p_l16768_13ef2174e0_5081 = _roots.bind(_Cell(value_5081))
                    finally:
                        _roots.heap.poll()
                    value_5083 = _roots.keep(local_t2p_l16768_13ef2174e0_5081)
                    value_5084 = _roots.keep(value_5083)
                value_5085 = _Cell(value_5084)
                _roots.operands[-1].append(value_5085)
                value_5086 = _Cell("productIcon")
                _roots.operands[-1].append(value_5086)
                value_5087 = _Cell(True)
                _roots.operands[-1].append(value_5087)
                value_5088 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5072, value_5074, value_5085, value_5086, value_5087)
                _roots.operands[-1].append(value_5088)
                value_5089 = _Cell(value_5088)
                _roots.operands[-1].append(value_5089)
                value_5090 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5061, value_5089)
            with _roots.heap.statement_context:
                value_5091 = state.global_packages_client_ui_primitives_src_icons__727d8e958e.get()
                _roots.operands[-1].append(value_5091)
                value_5092 = _Cell(value_5091)
                _roots.operands[-1].append(value_5092)
                value_5093 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5093)
                value_5094 = _Cell("productIcon")
                _roots.operands[-1].append(value_5094)
                value_5095 = _Cell(2.0)
                _roots.operands[-1].append(value_5095)
                value_5096 = _Cell("")
                _roots.operands[-1].append(value_5096)
                value_5097 = _Cell(True)
                _roots.operands[-1].append(value_5097)
                value_5098 = _Cell(True)
                _roots.operands[-1].append(value_5098)
                def value_5099():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5099()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5100 = _roots.keep(value_5099())
                value_5101 = _Cell(value_5100)
                _roots.operands[-1].append(value_5101)
                value_5102 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5093, value_5094, value_5095, value_5096, value_5097, value_5098, value_5101)
                _roots.operands[-1].append(value_5102)
                value_5103 = _Cell(value_5102)
                _roots.operands[-1].append(value_5103)
                value_5104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5104)
                value_5105 = _Cell(value_5104)
                _roots.operands[-1].append(value_5105)
                with _roots.heap.scope_context:
                    try:
                        value_5106 = "compact-outline"
                        value_5107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5106,))
                        value_5108 = _Cell(value_5107)
                        value_5109 = "regular"
                        value_5110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5109,))
                        value_5111 = _Cell(value_5110)
                        value_5112 = _Vector([value_5108, value_5111], 2)
                        local_t2p_l16769_2214d6791c_5112 = _roots.bind(_Cell(value_5112))
                    finally:
                        _roots.heap.poll()
                    value_5114 = _roots.keep(local_t2p_l16769_2214d6791c_5112)
                    value_5115 = _roots.keep(value_5114)
                value_5116 = _Cell(value_5115)
                _roots.operands[-1].append(value_5116)
                value_5117 = _Cell("productIcon")
                _roots.operands[-1].append(value_5117)
                value_5118 = _Cell(True)
                _roots.operands[-1].append(value_5118)
                value_5119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5103, value_5105, value_5116, value_5117, value_5118)
                _roots.operands[-1].append(value_5119)
                value_5120 = _Cell(value_5119)
                _roots.operands[-1].append(value_5120)
                value_5121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5092, value_5120)
            with _roots.heap.statement_context:
                value_5122 = state.global_packages_client_ui_primitives_src_icons__5f6df813de.get()
                _roots.operands[-1].append(value_5122)
                value_5123 = _Cell(value_5122)
                _roots.operands[-1].append(value_5123)
                value_5124 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5124)
                value_5125 = _Cell("productIcon")
                _roots.operands[-1].append(value_5125)
                value_5126 = _Cell(2.0)
                _roots.operands[-1].append(value_5126)
                value_5127 = _Cell("")
                _roots.operands[-1].append(value_5127)
                value_5128 = _Cell(True)
                _roots.operands[-1].append(value_5128)
                value_5129 = _Cell(True)
                _roots.operands[-1].append(value_5129)
                def value_5130():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5130()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5131 = _roots.keep(value_5130())
                value_5132 = _Cell(value_5131)
                _roots.operands[-1].append(value_5132)
                value_5133 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5124, value_5125, value_5126, value_5127, value_5128, value_5129, value_5132)
                _roots.operands[-1].append(value_5133)
                value_5134 = _Cell(value_5133)
                _roots.operands[-1].append(value_5134)
                value_5135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5135)
                value_5136 = _Cell(value_5135)
                _roots.operands[-1].append(value_5136)
                with _roots.heap.scope_context:
                    try:
                        value_5137 = "compact-outline"
                        value_5138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5137,))
                        value_5139 = _Cell(value_5138)
                        value_5140 = "medium"
                        value_5141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5140,))
                        value_5142 = _Cell(value_5141)
                        value_5143 = _Vector([value_5139, value_5142], 2)
                        local_t2p_l16770_3af30f7d19_5143 = _roots.bind(_Cell(value_5143))
                    finally:
                        _roots.heap.poll()
                    value_5145 = _roots.keep(local_t2p_l16770_3af30f7d19_5143)
                    value_5146 = _roots.keep(value_5145)
                value_5147 = _Cell(value_5146)
                _roots.operands[-1].append(value_5147)
                value_5148 = _Cell("productIcon")
                _roots.operands[-1].append(value_5148)
                value_5149 = _Cell(True)
                _roots.operands[-1].append(value_5149)
                value_5150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5134, value_5136, value_5147, value_5148, value_5149)
                _roots.operands[-1].append(value_5150)
                value_5151 = _Cell(value_5150)
                _roots.operands[-1].append(value_5151)
                value_5152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5123, value_5151)
            with _roots.heap.statement_context:
                value_5153 = state.global_packages_client_ui_primitives_src_icons__487e54c266.get()
                _roots.operands[-1].append(value_5153)
                value_5154 = _Cell(value_5153)
                _roots.operands[-1].append(value_5154)
                value_5155 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5155)
                value_5156 = _Cell("productIcon")
                _roots.operands[-1].append(value_5156)
                value_5157 = _Cell(2.0)
                _roots.operands[-1].append(value_5157)
                value_5158 = _Cell("")
                _roots.operands[-1].append(value_5158)
                value_5159 = _Cell(True)
                _roots.operands[-1].append(value_5159)
                value_5160 = _Cell(True)
                _roots.operands[-1].append(value_5160)
                def value_5161():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5161()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5162 = _roots.keep(value_5161())
                value_5163 = _Cell(value_5162)
                _roots.operands[-1].append(value_5163)
                value_5164 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5155, value_5156, value_5157, value_5158, value_5159, value_5160, value_5163)
                _roots.operands[-1].append(value_5164)
                value_5165 = _Cell(value_5164)
                _roots.operands[-1].append(value_5165)
                value_5166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5166)
                value_5167 = _Cell(value_5166)
                _roots.operands[-1].append(value_5167)
                with _roots.heap.scope_context:
                    try:
                        value_5168 = "shield-outline"
                        value_5169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5168,))
                        value_5170 = _Cell(value_5169)
                        value_5171 = "regular"
                        value_5172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5171,))
                        value_5173 = _Cell(value_5172)
                        value_5174 = _Vector([value_5170, value_5173], 2)
                        local_t2p_l16771_2a342d3933_5174 = _roots.bind(_Cell(value_5174))
                    finally:
                        _roots.heap.poll()
                    value_5176 = _roots.keep(local_t2p_l16771_2a342d3933_5174)
                    value_5177 = _roots.keep(value_5176)
                value_5178 = _Cell(value_5177)
                _roots.operands[-1].append(value_5178)
                value_5179 = _Cell("productIcon")
                _roots.operands[-1].append(value_5179)
                value_5180 = _Cell(True)
                _roots.operands[-1].append(value_5180)
                value_5181 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5165, value_5167, value_5178, value_5179, value_5180)
                _roots.operands[-1].append(value_5181)
                value_5182 = _Cell(value_5181)
                _roots.operands[-1].append(value_5182)
                value_5183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5154, value_5182)
            with _roots.heap.statement_context:
                value_5184 = state.global_packages_client_ui_primitives_src_icons__529d57dd8b.get()
                _roots.operands[-1].append(value_5184)
                value_5185 = _Cell(value_5184)
                _roots.operands[-1].append(value_5185)
                value_5186 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5186)
                value_5187 = _Cell("productIcon")
                _roots.operands[-1].append(value_5187)
                value_5188 = _Cell(2.0)
                _roots.operands[-1].append(value_5188)
                value_5189 = _Cell("")
                _roots.operands[-1].append(value_5189)
                value_5190 = _Cell(True)
                _roots.operands[-1].append(value_5190)
                value_5191 = _Cell(True)
                _roots.operands[-1].append(value_5191)
                def value_5192():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5192()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5193 = _roots.keep(value_5192())
                value_5194 = _Cell(value_5193)
                _roots.operands[-1].append(value_5194)
                value_5195 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5186, value_5187, value_5188, value_5189, value_5190, value_5191, value_5194)
                _roots.operands[-1].append(value_5195)
                value_5196 = _Cell(value_5195)
                _roots.operands[-1].append(value_5196)
                value_5197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5197)
                value_5198 = _Cell(value_5197)
                _roots.operands[-1].append(value_5198)
                with _roots.heap.scope_context:
                    try:
                        value_5199 = "shield-outline"
                        value_5200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5199,))
                        value_5201 = _Cell(value_5200)
                        value_5202 = "medium"
                        value_5203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5202,))
                        value_5204 = _Cell(value_5203)
                        value_5205 = _Vector([value_5201, value_5204], 2)
                        local_t2p_l16772_8643304e6a_5205 = _roots.bind(_Cell(value_5205))
                    finally:
                        _roots.heap.poll()
                    value_5207 = _roots.keep(local_t2p_l16772_8643304e6a_5205)
                    value_5208 = _roots.keep(value_5207)
                value_5209 = _Cell(value_5208)
                _roots.operands[-1].append(value_5209)
                value_5210 = _Cell("productIcon")
                _roots.operands[-1].append(value_5210)
                value_5211 = _Cell(True)
                _roots.operands[-1].append(value_5211)
                value_5212 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5196, value_5198, value_5209, value_5210, value_5211)
                _roots.operands[-1].append(value_5212)
                value_5213 = _Cell(value_5212)
                _roots.operands[-1].append(value_5213)
                value_5214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5185, value_5213)
            with _roots.heap.statement_context:
                value_5215 = state.global_packages_client_ui_primitives_src_icons__e71b66be7e.get()
                _roots.operands[-1].append(value_5215)
                value_5216 = _Cell(value_5215)
                _roots.operands[-1].append(value_5216)
                value_5217 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5217)
                value_5218 = _Cell("productIcon")
                _roots.operands[-1].append(value_5218)
                value_5219 = _Cell(2.0)
                _roots.operands[-1].append(value_5219)
                value_5220 = _Cell("")
                _roots.operands[-1].append(value_5220)
                value_5221 = _Cell(True)
                _roots.operands[-1].append(value_5221)
                value_5222 = _Cell(True)
                _roots.operands[-1].append(value_5222)
                def value_5223():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5223()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5224 = _roots.keep(value_5223())
                value_5225 = _Cell(value_5224)
                _roots.operands[-1].append(value_5225)
                value_5226 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5217, value_5218, value_5219, value_5220, value_5221, value_5222, value_5225)
                _roots.operands[-1].append(value_5226)
                value_5227 = _Cell(value_5226)
                _roots.operands[-1].append(value_5227)
                value_5228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5228)
                value_5229 = _Cell(value_5228)
                _roots.operands[-1].append(value_5229)
                with _roots.heap.scope_context:
                    try:
                        value_5230 = "check-circle-outline"
                        value_5231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5230,))
                        value_5232 = _Cell(value_5231)
                        value_5233 = "regular"
                        value_5234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5233,))
                        value_5235 = _Cell(value_5234)
                        value_5236 = _Vector([value_5232, value_5235], 2)
                        local_t2p_l16773_331e06fc32_5236 = _roots.bind(_Cell(value_5236))
                    finally:
                        _roots.heap.poll()
                    value_5238 = _roots.keep(local_t2p_l16773_331e06fc32_5236)
                    value_5239 = _roots.keep(value_5238)
                value_5240 = _Cell(value_5239)
                _roots.operands[-1].append(value_5240)
                value_5241 = _Cell("productIcon")
                _roots.operands[-1].append(value_5241)
                value_5242 = _Cell(True)
                _roots.operands[-1].append(value_5242)
                value_5243 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5227, value_5229, value_5240, value_5241, value_5242)
                _roots.operands[-1].append(value_5243)
                value_5244 = _Cell(value_5243)
                _roots.operands[-1].append(value_5244)
                value_5245 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5216, value_5244)
            with _roots.heap.statement_context:
                value_5246 = state.global_packages_client_ui_primitives_src_icons__8993ddc4d9.get()
                _roots.operands[-1].append(value_5246)
                value_5247 = _Cell(value_5246)
                _roots.operands[-1].append(value_5247)
                value_5248 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5248)
                value_5249 = _Cell("productIcon")
                _roots.operands[-1].append(value_5249)
                value_5250 = _Cell(2.0)
                _roots.operands[-1].append(value_5250)
                value_5251 = _Cell("")
                _roots.operands[-1].append(value_5251)
                value_5252 = _Cell(True)
                _roots.operands[-1].append(value_5252)
                value_5253 = _Cell(True)
                _roots.operands[-1].append(value_5253)
                def value_5254():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5254()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5255 = _roots.keep(value_5254())
                value_5256 = _Cell(value_5255)
                _roots.operands[-1].append(value_5256)
                value_5257 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5248, value_5249, value_5250, value_5251, value_5252, value_5253, value_5256)
                _roots.operands[-1].append(value_5257)
                value_5258 = _Cell(value_5257)
                _roots.operands[-1].append(value_5258)
                value_5259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5259)
                value_5260 = _Cell(value_5259)
                _roots.operands[-1].append(value_5260)
                with _roots.heap.scope_context:
                    try:
                        value_5261 = "check-circle-outline"
                        value_5262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5261,))
                        value_5263 = _Cell(value_5262)
                        value_5264 = "medium"
                        value_5265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5264,))
                        value_5266 = _Cell(value_5265)
                        value_5267 = _Vector([value_5263, value_5266], 2)
                        local_t2p_l16774_cdcf199a70_5267 = _roots.bind(_Cell(value_5267))
                    finally:
                        _roots.heap.poll()
                    value_5269 = _roots.keep(local_t2p_l16774_cdcf199a70_5267)
                    value_5270 = _roots.keep(value_5269)
                value_5271 = _Cell(value_5270)
                _roots.operands[-1].append(value_5271)
                value_5272 = _Cell("productIcon")
                _roots.operands[-1].append(value_5272)
                value_5273 = _Cell(True)
                _roots.operands[-1].append(value_5273)
                value_5274 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5258, value_5260, value_5271, value_5272, value_5273)
                _roots.operands[-1].append(value_5274)
                value_5275 = _Cell(value_5274)
                _roots.operands[-1].append(value_5275)
                value_5276 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5247, value_5275)
            with _roots.heap.statement_context:
                value_5277 = state.global_packages_client_ui_primitives_src_icons__34e329ad8c.get()
                _roots.operands[-1].append(value_5277)
                value_5278 = _Cell(value_5277)
                _roots.operands[-1].append(value_5278)
                value_5279 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5279)
                value_5280 = _Cell("productIcon")
                _roots.operands[-1].append(value_5280)
                value_5281 = _Cell(2.0)
                _roots.operands[-1].append(value_5281)
                value_5282 = _Cell("")
                _roots.operands[-1].append(value_5282)
                value_5283 = _Cell(True)
                _roots.operands[-1].append(value_5283)
                value_5284 = _Cell(True)
                _roots.operands[-1].append(value_5284)
                def value_5285():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5285()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5286 = _roots.keep(value_5285())
                value_5287 = _Cell(value_5286)
                _roots.operands[-1].append(value_5287)
                value_5288 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5279, value_5280, value_5281, value_5282, value_5283, value_5284, value_5287)
                _roots.operands[-1].append(value_5288)
                value_5289 = _Cell(value_5288)
                _roots.operands[-1].append(value_5289)
                value_5290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5290)
                value_5291 = _Cell(value_5290)
                _roots.operands[-1].append(value_5291)
                with _roots.heap.scope_context:
                    try:
                        value_5292 = "unarchive-outline"
                        value_5293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5292,))
                        value_5294 = _Cell(value_5293)
                        value_5295 = "regular"
                        value_5296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5295,))
                        value_5297 = _Cell(value_5296)
                        value_5298 = _Vector([value_5294, value_5297], 2)
                        local_t2p_l16775_59b7886860_5298 = _roots.bind(_Cell(value_5298))
                    finally:
                        _roots.heap.poll()
                    value_5300 = _roots.keep(local_t2p_l16775_59b7886860_5298)
                    value_5301 = _roots.keep(value_5300)
                value_5302 = _Cell(value_5301)
                _roots.operands[-1].append(value_5302)
                value_5303 = _Cell("productIcon")
                _roots.operands[-1].append(value_5303)
                value_5304 = _Cell(True)
                _roots.operands[-1].append(value_5304)
                value_5305 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5289, value_5291, value_5302, value_5303, value_5304)
                _roots.operands[-1].append(value_5305)
                value_5306 = _Cell(value_5305)
                _roots.operands[-1].append(value_5306)
                value_5307 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5278, value_5306)
            with _roots.heap.statement_context:
                value_5308 = state.global_packages_client_ui_primitives_src_icons__d4a998ad62.get()
                _roots.operands[-1].append(value_5308)
                value_5309 = _Cell(value_5308)
                _roots.operands[-1].append(value_5309)
                value_5310 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5310)
                value_5311 = _Cell("productIcon")
                _roots.operands[-1].append(value_5311)
                value_5312 = _Cell(2.0)
                _roots.operands[-1].append(value_5312)
                value_5313 = _Cell("")
                _roots.operands[-1].append(value_5313)
                value_5314 = _Cell(True)
                _roots.operands[-1].append(value_5314)
                value_5315 = _Cell(True)
                _roots.operands[-1].append(value_5315)
                def value_5316():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5316()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5317 = _roots.keep(value_5316())
                value_5318 = _Cell(value_5317)
                _roots.operands[-1].append(value_5318)
                value_5319 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5310, value_5311, value_5312, value_5313, value_5314, value_5315, value_5318)
                _roots.operands[-1].append(value_5319)
                value_5320 = _Cell(value_5319)
                _roots.operands[-1].append(value_5320)
                value_5321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5321)
                value_5322 = _Cell(value_5321)
                _roots.operands[-1].append(value_5322)
                with _roots.heap.scope_context:
                    try:
                        value_5323 = "unarchive-outline"
                        value_5324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5323,))
                        value_5325 = _Cell(value_5324)
                        value_5326 = "medium"
                        value_5327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5326,))
                        value_5328 = _Cell(value_5327)
                        value_5329 = _Vector([value_5325, value_5328], 2)
                        local_t2p_l16776_1867d1f955_5329 = _roots.bind(_Cell(value_5329))
                    finally:
                        _roots.heap.poll()
                    value_5331 = _roots.keep(local_t2p_l16776_1867d1f955_5329)
                    value_5332 = _roots.keep(value_5331)
                value_5333 = _Cell(value_5332)
                _roots.operands[-1].append(value_5333)
                value_5334 = _Cell("productIcon")
                _roots.operands[-1].append(value_5334)
                value_5335 = _Cell(True)
                _roots.operands[-1].append(value_5335)
                value_5336 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5320, value_5322, value_5333, value_5334, value_5335)
                _roots.operands[-1].append(value_5336)
                value_5337 = _Cell(value_5336)
                _roots.operands[-1].append(value_5337)
                value_5338 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5309, value_5337)
            with _roots.heap.statement_context:
                value_5339 = state.global_packages_client_ui_primitives_src_icons__8f202da2b8.get()
                _roots.operands[-1].append(value_5339)
                value_5340 = _Cell(value_5339)
                _roots.operands[-1].append(value_5340)
                value_5341 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5341)
                value_5342 = _Cell("productIcon")
                _roots.operands[-1].append(value_5342)
                value_5343 = _Cell(2.0)
                _roots.operands[-1].append(value_5343)
                value_5344 = _Cell("")
                _roots.operands[-1].append(value_5344)
                value_5345 = _Cell(True)
                _roots.operands[-1].append(value_5345)
                value_5346 = _Cell(True)
                _roots.operands[-1].append(value_5346)
                def value_5347():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5347()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5348 = _roots.keep(value_5347())
                value_5349 = _Cell(value_5348)
                _roots.operands[-1].append(value_5349)
                value_5350 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5341, value_5342, value_5343, value_5344, value_5345, value_5346, value_5349)
                _roots.operands[-1].append(value_5350)
                value_5351 = _Cell(value_5350)
                _roots.operands[-1].append(value_5351)
                value_5352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5352)
                value_5353 = _Cell(value_5352)
                _roots.operands[-1].append(value_5353)
                with _roots.heap.scope_context:
                    try:
                        value_5354 = "pin-outline"
                        value_5355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5354,))
                        value_5356 = _Cell(value_5355)
                        value_5357 = "regular"
                        value_5358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5357,))
                        value_5359 = _Cell(value_5358)
                        value_5360 = _Vector([value_5356, value_5359], 2)
                        local_t2p_l16777_7db691f3ff_5360 = _roots.bind(_Cell(value_5360))
                    finally:
                        _roots.heap.poll()
                    value_5362 = _roots.keep(local_t2p_l16777_7db691f3ff_5360)
                    value_5363 = _roots.keep(value_5362)
                value_5364 = _Cell(value_5363)
                _roots.operands[-1].append(value_5364)
                value_5365 = _Cell("productIcon")
                _roots.operands[-1].append(value_5365)
                value_5366 = _Cell(True)
                _roots.operands[-1].append(value_5366)
                value_5367 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5351, value_5353, value_5364, value_5365, value_5366)
                _roots.operands[-1].append(value_5367)
                value_5368 = _Cell(value_5367)
                _roots.operands[-1].append(value_5368)
                value_5369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5340, value_5368)
            with _roots.heap.statement_context:
                value_5370 = state.global_packages_client_ui_primitives_src_icons__9dacbe50b5.get()
                _roots.operands[-1].append(value_5370)
                value_5371 = _Cell(value_5370)
                _roots.operands[-1].append(value_5371)
                value_5372 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5372)
                value_5373 = _Cell("productIcon")
                _roots.operands[-1].append(value_5373)
                value_5374 = _Cell(2.0)
                _roots.operands[-1].append(value_5374)
                value_5375 = _Cell("")
                _roots.operands[-1].append(value_5375)
                value_5376 = _Cell(True)
                _roots.operands[-1].append(value_5376)
                value_5377 = _Cell(True)
                _roots.operands[-1].append(value_5377)
                def value_5378():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5378()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5379 = _roots.keep(value_5378())
                value_5380 = _Cell(value_5379)
                _roots.operands[-1].append(value_5380)
                value_5381 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5372, value_5373, value_5374, value_5375, value_5376, value_5377, value_5380)
                _roots.operands[-1].append(value_5381)
                value_5382 = _Cell(value_5381)
                _roots.operands[-1].append(value_5382)
                value_5383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5383)
                value_5384 = _Cell(value_5383)
                _roots.operands[-1].append(value_5384)
                with _roots.heap.scope_context:
                    try:
                        value_5385 = "pin-outline"
                        value_5386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5385,))
                        value_5387 = _Cell(value_5386)
                        value_5388 = "medium"
                        value_5389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5388,))
                        value_5390 = _Cell(value_5389)
                        value_5391 = _Vector([value_5387, value_5390], 2)
                        local_t2p_l16778_1ae25f8ced_5391 = _roots.bind(_Cell(value_5391))
                    finally:
                        _roots.heap.poll()
                    value_5393 = _roots.keep(local_t2p_l16778_1ae25f8ced_5391)
                    value_5394 = _roots.keep(value_5393)
                value_5395 = _Cell(value_5394)
                _roots.operands[-1].append(value_5395)
                value_5396 = _Cell("productIcon")
                _roots.operands[-1].append(value_5396)
                value_5397 = _Cell(True)
                _roots.operands[-1].append(value_5397)
                value_5398 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5382, value_5384, value_5395, value_5396, value_5397)
                _roots.operands[-1].append(value_5398)
                value_5399 = _Cell(value_5398)
                _roots.operands[-1].append(value_5399)
                value_5400 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5371, value_5399)
            with _roots.heap.statement_context:
                value_5401 = state.global_packages_client_ui_primitives_src_icons__6615da1c49.get()
                _roots.operands[-1].append(value_5401)
                value_5402 = _Cell(value_5401)
                _roots.operands[-1].append(value_5402)
                value_5403 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5403)
                value_5404 = _Cell("productIcon")
                _roots.operands[-1].append(value_5404)
                value_5405 = _Cell(2.0)
                _roots.operands[-1].append(value_5405)
                value_5406 = _Cell("")
                _roots.operands[-1].append(value_5406)
                value_5407 = _Cell(True)
                _roots.operands[-1].append(value_5407)
                value_5408 = _Cell(True)
                _roots.operands[-1].append(value_5408)
                def value_5409():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5409()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5410 = _roots.keep(value_5409())
                value_5411 = _Cell(value_5410)
                _roots.operands[-1].append(value_5411)
                value_5412 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5403, value_5404, value_5405, value_5406, value_5407, value_5408, value_5411)
                _roots.operands[-1].append(value_5412)
                value_5413 = _Cell(value_5412)
                _roots.operands[-1].append(value_5413)
                value_5414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5414)
                value_5415 = _Cell(value_5414)
                _roots.operands[-1].append(value_5415)
                with _roots.heap.scope_context:
                    try:
                        value_5416 = "pin-fill"
                        value_5417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5416,))
                        value_5418 = _Cell(value_5417)
                        value_5419 = "regular"
                        value_5420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5419,))
                        value_5421 = _Cell(value_5420)
                        value_5422 = _Vector([value_5418, value_5421], 2)
                        local_t2p_l16779_90c1a458d8_5422 = _roots.bind(_Cell(value_5422))
                    finally:
                        _roots.heap.poll()
                    value_5424 = _roots.keep(local_t2p_l16779_90c1a458d8_5422)
                    value_5425 = _roots.keep(value_5424)
                value_5426 = _Cell(value_5425)
                _roots.operands[-1].append(value_5426)
                value_5427 = _Cell("productIcon")
                _roots.operands[-1].append(value_5427)
                value_5428 = _Cell(True)
                _roots.operands[-1].append(value_5428)
                value_5429 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5413, value_5415, value_5426, value_5427, value_5428)
                _roots.operands[-1].append(value_5429)
                value_5430 = _Cell(value_5429)
                _roots.operands[-1].append(value_5430)
                value_5431 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5402, value_5430)
            with _roots.heap.statement_context:
                value_5432 = state.global_packages_client_ui_primitives_src_icons__88bb6cddc3.get()
                _roots.operands[-1].append(value_5432)
                value_5433 = _Cell(value_5432)
                _roots.operands[-1].append(value_5433)
                value_5434 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5434)
                value_5435 = _Cell("productIcon")
                _roots.operands[-1].append(value_5435)
                value_5436 = _Cell(2.0)
                _roots.operands[-1].append(value_5436)
                value_5437 = _Cell("")
                _roots.operands[-1].append(value_5437)
                value_5438 = _Cell(True)
                _roots.operands[-1].append(value_5438)
                value_5439 = _Cell(True)
                _roots.operands[-1].append(value_5439)
                def value_5440():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5440()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5441 = _roots.keep(value_5440())
                value_5442 = _Cell(value_5441)
                _roots.operands[-1].append(value_5442)
                value_5443 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5434, value_5435, value_5436, value_5437, value_5438, value_5439, value_5442)
                _roots.operands[-1].append(value_5443)
                value_5444 = _Cell(value_5443)
                _roots.operands[-1].append(value_5444)
                value_5445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5445)
                value_5446 = _Cell(value_5445)
                _roots.operands[-1].append(value_5446)
                with _roots.heap.scope_context:
                    try:
                        value_5447 = "pin-fill"
                        value_5448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5447,))
                        value_5449 = _Cell(value_5448)
                        value_5450 = "medium"
                        value_5451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5450,))
                        value_5452 = _Cell(value_5451)
                        value_5453 = _Vector([value_5449, value_5452], 2)
                        local_t2p_l16780_f0b31da4fd_5453 = _roots.bind(_Cell(value_5453))
                    finally:
                        _roots.heap.poll()
                    value_5455 = _roots.keep(local_t2p_l16780_f0b31da4fd_5453)
                    value_5456 = _roots.keep(value_5455)
                value_5457 = _Cell(value_5456)
                _roots.operands[-1].append(value_5457)
                value_5458 = _Cell("productIcon")
                _roots.operands[-1].append(value_5458)
                value_5459 = _Cell(True)
                _roots.operands[-1].append(value_5459)
                value_5460 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5444, value_5446, value_5457, value_5458, value_5459)
                _roots.operands[-1].append(value_5460)
                value_5461 = _Cell(value_5460)
                _roots.operands[-1].append(value_5461)
                value_5462 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5433, value_5461)
            with _roots.heap.statement_context:
                value_5463 = state.global_packages_client_ui_primitives_src_icons__59edbf5edc.get()
                _roots.operands[-1].append(value_5463)
                value_5464 = _Cell(value_5463)
                _roots.operands[-1].append(value_5464)
                value_5465 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5465)
                value_5466 = _Cell("productIcon")
                _roots.operands[-1].append(value_5466)
                value_5467 = _Cell(2.0)
                _roots.operands[-1].append(value_5467)
                value_5468 = _Cell("")
                _roots.operands[-1].append(value_5468)
                value_5469 = _Cell(True)
                _roots.operands[-1].append(value_5469)
                value_5470 = _Cell(True)
                _roots.operands[-1].append(value_5470)
                def value_5471():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5471()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5472 = _roots.keep(value_5471())
                value_5473 = _Cell(value_5472)
                _roots.operands[-1].append(value_5473)
                value_5474 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5465, value_5466, value_5467, value_5468, value_5469, value_5470, value_5473)
                _roots.operands[-1].append(value_5474)
                value_5475 = _Cell(value_5474)
                _roots.operands[-1].append(value_5475)
                value_5476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5476)
                value_5477 = _Cell(value_5476)
                _roots.operands[-1].append(value_5477)
                with _roots.heap.scope_context:
                    try:
                        value_5478 = "flat-list-outline"
                        value_5479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5478,))
                        value_5480 = _Cell(value_5479)
                        value_5481 = "regular"
                        value_5482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5481,))
                        value_5483 = _Cell(value_5482)
                        value_5484 = _Vector([value_5480, value_5483], 2)
                        local_t2p_l16781_fb7495fb40_5484 = _roots.bind(_Cell(value_5484))
                    finally:
                        _roots.heap.poll()
                    value_5486 = _roots.keep(local_t2p_l16781_fb7495fb40_5484)
                    value_5487 = _roots.keep(value_5486)
                value_5488 = _Cell(value_5487)
                _roots.operands[-1].append(value_5488)
                value_5489 = _Cell("productIcon")
                _roots.operands[-1].append(value_5489)
                value_5490 = _Cell(True)
                _roots.operands[-1].append(value_5490)
                value_5491 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5475, value_5477, value_5488, value_5489, value_5490)
                _roots.operands[-1].append(value_5491)
                value_5492 = _Cell(value_5491)
                _roots.operands[-1].append(value_5492)
                value_5493 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5464, value_5492)
            with _roots.heap.statement_context:
                value_5494 = state.global_packages_client_ui_primitives_src_icons__36816b8e8e.get()
                _roots.operands[-1].append(value_5494)
                value_5495 = _Cell(value_5494)
                _roots.operands[-1].append(value_5495)
                value_5496 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5496)
                value_5497 = _Cell("productIcon")
                _roots.operands[-1].append(value_5497)
                value_5498 = _Cell(2.0)
                _roots.operands[-1].append(value_5498)
                value_5499 = _Cell("")
                _roots.operands[-1].append(value_5499)
                value_5500 = _Cell(True)
                _roots.operands[-1].append(value_5500)
                value_5501 = _Cell(True)
                _roots.operands[-1].append(value_5501)
                def value_5502():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5502()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5503 = _roots.keep(value_5502())
                value_5504 = _Cell(value_5503)
                _roots.operands[-1].append(value_5504)
                value_5505 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5496, value_5497, value_5498, value_5499, value_5500, value_5501, value_5504)
                _roots.operands[-1].append(value_5505)
                value_5506 = _Cell(value_5505)
                _roots.operands[-1].append(value_5506)
                value_5507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5507)
                value_5508 = _Cell(value_5507)
                _roots.operands[-1].append(value_5508)
                with _roots.heap.scope_context:
                    try:
                        value_5509 = "flat-list-outline"
                        value_5510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5509,))
                        value_5511 = _Cell(value_5510)
                        value_5512 = "medium"
                        value_5513 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5512,))
                        value_5514 = _Cell(value_5513)
                        value_5515 = _Vector([value_5511, value_5514], 2)
                        local_t2p_l16782_e29030869c_5515 = _roots.bind(_Cell(value_5515))
                    finally:
                        _roots.heap.poll()
                    value_5517 = _roots.keep(local_t2p_l16782_e29030869c_5515)
                    value_5518 = _roots.keep(value_5517)
                value_5519 = _Cell(value_5518)
                _roots.operands[-1].append(value_5519)
                value_5520 = _Cell("productIcon")
                _roots.operands[-1].append(value_5520)
                value_5521 = _Cell(True)
                _roots.operands[-1].append(value_5521)
                value_5522 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5506, value_5508, value_5519, value_5520, value_5521)
                _roots.operands[-1].append(value_5522)
                value_5523 = _Cell(value_5522)
                _roots.operands[-1].append(value_5523)
                value_5524 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5495, value_5523)
            with _roots.heap.statement_context:
                value_5525 = state.global_packages_client_ui_primitives_src_icons__6358854ebb.get()
                _roots.operands[-1].append(value_5525)
                value_5526 = _Cell(value_5525)
                _roots.operands[-1].append(value_5526)
                value_5527 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5527)
                value_5528 = _Cell("productIcon")
                _roots.operands[-1].append(value_5528)
                value_5529 = _Cell(2.0)
                _roots.operands[-1].append(value_5529)
                value_5530 = _Cell("")
                _roots.operands[-1].append(value_5530)
                value_5531 = _Cell(True)
                _roots.operands[-1].append(value_5531)
                value_5532 = _Cell(True)
                _roots.operands[-1].append(value_5532)
                def value_5533():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5533()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5534 = _roots.keep(value_5533())
                value_5535 = _Cell(value_5534)
                _roots.operands[-1].append(value_5535)
                value_5536 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5527, value_5528, value_5529, value_5530, value_5531, value_5532, value_5535)
                _roots.operands[-1].append(value_5536)
                value_5537 = _Cell(value_5536)
                _roots.operands[-1].append(value_5537)
                value_5538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5538)
                value_5539 = _Cell(value_5538)
                _roots.operands[-1].append(value_5539)
                with _roots.heap.scope_context:
                    try:
                        value_5540 = "workspace-tree-outline"
                        value_5541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5540,))
                        value_5542 = _Cell(value_5541)
                        value_5543 = "regular"
                        value_5544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5543,))
                        value_5545 = _Cell(value_5544)
                        value_5546 = _Vector([value_5542, value_5545], 2)
                        local_t2p_l16783_22958b74e7_5546 = _roots.bind(_Cell(value_5546))
                    finally:
                        _roots.heap.poll()
                    value_5548 = _roots.keep(local_t2p_l16783_22958b74e7_5546)
                    value_5549 = _roots.keep(value_5548)
                value_5550 = _Cell(value_5549)
                _roots.operands[-1].append(value_5550)
                value_5551 = _Cell("productIcon")
                _roots.operands[-1].append(value_5551)
                value_5552 = _Cell(True)
                _roots.operands[-1].append(value_5552)
                value_5553 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5537, value_5539, value_5550, value_5551, value_5552)
                _roots.operands[-1].append(value_5553)
                value_5554 = _Cell(value_5553)
                _roots.operands[-1].append(value_5554)
                value_5555 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5526, value_5554)
            with _roots.heap.statement_context:
                value_5556 = state.global_packages_client_ui_primitives_src_icons__d4c30f6274.get()
                _roots.operands[-1].append(value_5556)
                value_5557 = _Cell(value_5556)
                _roots.operands[-1].append(value_5557)
                value_5558 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5558)
                value_5559 = _Cell("productIcon")
                _roots.operands[-1].append(value_5559)
                value_5560 = _Cell(2.0)
                _roots.operands[-1].append(value_5560)
                value_5561 = _Cell("")
                _roots.operands[-1].append(value_5561)
                value_5562 = _Cell(True)
                _roots.operands[-1].append(value_5562)
                value_5563 = _Cell(True)
                _roots.operands[-1].append(value_5563)
                def value_5564():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5564()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5565 = _roots.keep(value_5564())
                value_5566 = _Cell(value_5565)
                _roots.operands[-1].append(value_5566)
                value_5567 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5558, value_5559, value_5560, value_5561, value_5562, value_5563, value_5566)
                _roots.operands[-1].append(value_5567)
                value_5568 = _Cell(value_5567)
                _roots.operands[-1].append(value_5568)
                value_5569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5569)
                value_5570 = _Cell(value_5569)
                _roots.operands[-1].append(value_5570)
                with _roots.heap.scope_context:
                    try:
                        value_5571 = "workspace-tree-outline"
                        value_5572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5571,))
                        value_5573 = _Cell(value_5572)
                        value_5574 = "medium"
                        value_5575 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5574,))
                        value_5576 = _Cell(value_5575)
                        value_5577 = _Vector([value_5573, value_5576], 2)
                        local_t2p_l16784_89597693d8_5577 = _roots.bind(_Cell(value_5577))
                    finally:
                        _roots.heap.poll()
                    value_5579 = _roots.keep(local_t2p_l16784_89597693d8_5577)
                    value_5580 = _roots.keep(value_5579)
                value_5581 = _Cell(value_5580)
                _roots.operands[-1].append(value_5581)
                value_5582 = _Cell("productIcon")
                _roots.operands[-1].append(value_5582)
                value_5583 = _Cell(True)
                _roots.operands[-1].append(value_5583)
                value_5584 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5568, value_5570, value_5581, value_5582, value_5583)
                _roots.operands[-1].append(value_5584)
                value_5585 = _Cell(value_5584)
                _roots.operands[-1].append(value_5585)
                value_5586 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5557, value_5585)
            with _roots.heap.statement_context:
                value_5587 = state.global_packages_client_ui_primitives_src_icons__189995f2b0.get()
                _roots.operands[-1].append(value_5587)
                value_5588 = _Cell(value_5587)
                _roots.operands[-1].append(value_5588)
                value_5589 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5589)
                value_5590 = _Cell("productIcon")
                _roots.operands[-1].append(value_5590)
                value_5591 = _Cell(2.0)
                _roots.operands[-1].append(value_5591)
                value_5592 = _Cell("")
                _roots.operands[-1].append(value_5592)
                value_5593 = _Cell(True)
                _roots.operands[-1].append(value_5593)
                value_5594 = _Cell(True)
                _roots.operands[-1].append(value_5594)
                def value_5595():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5595()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5596 = _roots.keep(value_5595())
                value_5597 = _Cell(value_5596)
                _roots.operands[-1].append(value_5597)
                value_5598 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5589, value_5590, value_5591, value_5592, value_5593, value_5594, value_5597)
                _roots.operands[-1].append(value_5598)
                value_5599 = _Cell(value_5598)
                _roots.operands[-1].append(value_5599)
                value_5600 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5600)
                value_5601 = _Cell(value_5600)
                _roots.operands[-1].append(value_5601)
                with _roots.heap.scope_context:
                    try:
                        value_5602 = "chevrons-up-down-outline"
                        value_5603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5602,))
                        value_5604 = _Cell(value_5603)
                        value_5605 = "regular"
                        value_5606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5605,))
                        value_5607 = _Cell(value_5606)
                        value_5608 = _Vector([value_5604, value_5607], 2)
                        local_t2p_l16785_48a1c6132b_5608 = _roots.bind(_Cell(value_5608))
                    finally:
                        _roots.heap.poll()
                    value_5610 = _roots.keep(local_t2p_l16785_48a1c6132b_5608)
                    value_5611 = _roots.keep(value_5610)
                value_5612 = _Cell(value_5611)
                _roots.operands[-1].append(value_5612)
                value_5613 = _Cell("productIcon")
                _roots.operands[-1].append(value_5613)
                value_5614 = _Cell(True)
                _roots.operands[-1].append(value_5614)
                value_5615 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5599, value_5601, value_5612, value_5613, value_5614)
                _roots.operands[-1].append(value_5615)
                value_5616 = _Cell(value_5615)
                _roots.operands[-1].append(value_5616)
                value_5617 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5588, value_5616)
            with _roots.heap.statement_context:
                value_5618 = state.global_packages_client_ui_primitives_src_icons__88752017fd.get()
                _roots.operands[-1].append(value_5618)
                value_5619 = _Cell(value_5618)
                _roots.operands[-1].append(value_5619)
                value_5620 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5620)
                value_5621 = _Cell("productIcon")
                _roots.operands[-1].append(value_5621)
                value_5622 = _Cell(2.0)
                _roots.operands[-1].append(value_5622)
                value_5623 = _Cell("")
                _roots.operands[-1].append(value_5623)
                value_5624 = _Cell(True)
                _roots.operands[-1].append(value_5624)
                value_5625 = _Cell(True)
                _roots.operands[-1].append(value_5625)
                def value_5626():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5626()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5627 = _roots.keep(value_5626())
                value_5628 = _Cell(value_5627)
                _roots.operands[-1].append(value_5628)
                value_5629 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5620, value_5621, value_5622, value_5623, value_5624, value_5625, value_5628)
                _roots.operands[-1].append(value_5629)
                value_5630 = _Cell(value_5629)
                _roots.operands[-1].append(value_5630)
                value_5631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5631)
                value_5632 = _Cell(value_5631)
                _roots.operands[-1].append(value_5632)
                with _roots.heap.scope_context:
                    try:
                        value_5633 = "chevrons-up-down-outline"
                        value_5634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5633,))
                        value_5635 = _Cell(value_5634)
                        value_5636 = "medium"
                        value_5637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5636,))
                        value_5638 = _Cell(value_5637)
                        value_5639 = _Vector([value_5635, value_5638], 2)
                        local_t2p_l16786_2e5c7180f5_5639 = _roots.bind(_Cell(value_5639))
                    finally:
                        _roots.heap.poll()
                    value_5641 = _roots.keep(local_t2p_l16786_2e5c7180f5_5639)
                    value_5642 = _roots.keep(value_5641)
                value_5643 = _Cell(value_5642)
                _roots.operands[-1].append(value_5643)
                value_5644 = _Cell("productIcon")
                _roots.operands[-1].append(value_5644)
                value_5645 = _Cell(True)
                _roots.operands[-1].append(value_5645)
                value_5646 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5630, value_5632, value_5643, value_5644, value_5645)
                _roots.operands[-1].append(value_5646)
                value_5647 = _Cell(value_5646)
                _roots.operands[-1].append(value_5647)
                value_5648 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5619, value_5647)
            with _roots.heap.statement_context:
                value_5649 = state.global_packages_client_ui_primitives_src_icons__762d7a0a95.get()
                _roots.operands[-1].append(value_5649)
                value_5650 = _Cell(value_5649)
                _roots.operands[-1].append(value_5650)
                value_5651 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5651)
                value_5652 = _Cell("productIcon")
                _roots.operands[-1].append(value_5652)
                value_5653 = _Cell(2.0)
                _roots.operands[-1].append(value_5653)
                value_5654 = _Cell("")
                _roots.operands[-1].append(value_5654)
                value_5655 = _Cell(True)
                _roots.operands[-1].append(value_5655)
                value_5656 = _Cell(True)
                _roots.operands[-1].append(value_5656)
                def value_5657():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5657()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5658 = _roots.keep(value_5657())
                value_5659 = _Cell(value_5658)
                _roots.operands[-1].append(value_5659)
                value_5660 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5651, value_5652, value_5653, value_5654, value_5655, value_5656, value_5659)
                _roots.operands[-1].append(value_5660)
                value_5661 = _Cell(value_5660)
                _roots.operands[-1].append(value_5661)
                value_5662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5662)
                value_5663 = _Cell(value_5662)
                _roots.operands[-1].append(value_5663)
                with _roots.heap.scope_context:
                    try:
                        value_5664 = "drag-handle-outline"
                        value_5665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5664,))
                        value_5666 = _Cell(value_5665)
                        value_5667 = "regular"
                        value_5668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5667,))
                        value_5669 = _Cell(value_5668)
                        value_5670 = _Vector([value_5666, value_5669], 2)
                        local_t2p_l16787_95cbb2e479_5670 = _roots.bind(_Cell(value_5670))
                    finally:
                        _roots.heap.poll()
                    value_5672 = _roots.keep(local_t2p_l16787_95cbb2e479_5670)
                    value_5673 = _roots.keep(value_5672)
                value_5674 = _Cell(value_5673)
                _roots.operands[-1].append(value_5674)
                value_5675 = _Cell("productIcon")
                _roots.operands[-1].append(value_5675)
                value_5676 = _Cell(True)
                _roots.operands[-1].append(value_5676)
                value_5677 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5661, value_5663, value_5674, value_5675, value_5676)
                _roots.operands[-1].append(value_5677)
                value_5678 = _Cell(value_5677)
                _roots.operands[-1].append(value_5678)
                value_5679 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5650, value_5678)
            with _roots.heap.statement_context:
                value_5680 = state.global_packages_client_ui_primitives_src_icons__a6bfe9074b.get()
                _roots.operands[-1].append(value_5680)
                value_5681 = _Cell(value_5680)
                _roots.operands[-1].append(value_5681)
                value_5682 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5682)
                value_5683 = _Cell("productIcon")
                _roots.operands[-1].append(value_5683)
                value_5684 = _Cell(2.0)
                _roots.operands[-1].append(value_5684)
                value_5685 = _Cell("")
                _roots.operands[-1].append(value_5685)
                value_5686 = _Cell(True)
                _roots.operands[-1].append(value_5686)
                value_5687 = _Cell(True)
                _roots.operands[-1].append(value_5687)
                def value_5688():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5688()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5689 = _roots.keep(value_5688())
                value_5690 = _Cell(value_5689)
                _roots.operands[-1].append(value_5690)
                value_5691 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5682, value_5683, value_5684, value_5685, value_5686, value_5687, value_5690)
                _roots.operands[-1].append(value_5691)
                value_5692 = _Cell(value_5691)
                _roots.operands[-1].append(value_5692)
                value_5693 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5693)
                value_5694 = _Cell(value_5693)
                _roots.operands[-1].append(value_5694)
                with _roots.heap.scope_context:
                    try:
                        value_5695 = "drag-handle-outline"
                        value_5696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5695,))
                        value_5697 = _Cell(value_5696)
                        value_5698 = "medium"
                        value_5699 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5698,))
                        value_5700 = _Cell(value_5699)
                        value_5701 = _Vector([value_5697, value_5700], 2)
                        local_t2p_l16788_4e8f79503a_5701 = _roots.bind(_Cell(value_5701))
                    finally:
                        _roots.heap.poll()
                    value_5703 = _roots.keep(local_t2p_l16788_4e8f79503a_5701)
                    value_5704 = _roots.keep(value_5703)
                value_5705 = _Cell(value_5704)
                _roots.operands[-1].append(value_5705)
                value_5706 = _Cell("productIcon")
                _roots.operands[-1].append(value_5706)
                value_5707 = _Cell(True)
                _roots.operands[-1].append(value_5707)
                value_5708 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5692, value_5694, value_5705, value_5706, value_5707)
                _roots.operands[-1].append(value_5708)
                value_5709 = _Cell(value_5708)
                _roots.operands[-1].append(value_5709)
                value_5710 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5681, value_5709)
            with _roots.heap.statement_context:
                value_5711 = state.global_packages_client_ui_primitives_src_icons__bb38bcb593.get()
                _roots.operands[-1].append(value_5711)
                value_5712 = _Cell(value_5711)
                _roots.operands[-1].append(value_5712)
                value_5713 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5713)
                value_5714 = _Cell("productIcon")
                _roots.operands[-1].append(value_5714)
                value_5715 = _Cell(2.0)
                _roots.operands[-1].append(value_5715)
                value_5716 = _Cell("")
                _roots.operands[-1].append(value_5716)
                value_5717 = _Cell(True)
                _roots.operands[-1].append(value_5717)
                value_5718 = _Cell(True)
                _roots.operands[-1].append(value_5718)
                def value_5719():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5719()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5720 = _roots.keep(value_5719())
                value_5721 = _Cell(value_5720)
                _roots.operands[-1].append(value_5721)
                value_5722 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5713, value_5714, value_5715, value_5716, value_5717, value_5718, value_5721)
                _roots.operands[-1].append(value_5722)
                value_5723 = _Cell(value_5722)
                _roots.operands[-1].append(value_5723)
                value_5724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5724)
                value_5725 = _Cell(value_5724)
                _roots.operands[-1].append(value_5725)
                with _roots.heap.scope_context:
                    try:
                        value_5726 = "archive-off-outline"
                        value_5727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5726,))
                        value_5728 = _Cell(value_5727)
                        value_5729 = "regular"
                        value_5730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5729,))
                        value_5731 = _Cell(value_5730)
                        value_5732 = _Vector([value_5728, value_5731], 2)
                        local_t2p_l16789_656aab1341_5732 = _roots.bind(_Cell(value_5732))
                    finally:
                        _roots.heap.poll()
                    value_5734 = _roots.keep(local_t2p_l16789_656aab1341_5732)
                    value_5735 = _roots.keep(value_5734)
                value_5736 = _Cell(value_5735)
                _roots.operands[-1].append(value_5736)
                value_5737 = _Cell("productIcon")
                _roots.operands[-1].append(value_5737)
                value_5738 = _Cell(True)
                _roots.operands[-1].append(value_5738)
                value_5739 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5723, value_5725, value_5736, value_5737, value_5738)
                _roots.operands[-1].append(value_5739)
                value_5740 = _Cell(value_5739)
                _roots.operands[-1].append(value_5740)
                value_5741 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5712, value_5740)
            with _roots.heap.statement_context:
                value_5742 = state.global_packages_client_ui_primitives_src_icons__f4e9b2be9f.get()
                _roots.operands[-1].append(value_5742)
                value_5743 = _Cell(value_5742)
                _roots.operands[-1].append(value_5743)
                value_5744 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5744)
                value_5745 = _Cell("productIcon")
                _roots.operands[-1].append(value_5745)
                value_5746 = _Cell(2.0)
                _roots.operands[-1].append(value_5746)
                value_5747 = _Cell("")
                _roots.operands[-1].append(value_5747)
                value_5748 = _Cell(True)
                _roots.operands[-1].append(value_5748)
                value_5749 = _Cell(True)
                _roots.operands[-1].append(value_5749)
                def value_5750():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5750()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5751 = _roots.keep(value_5750())
                value_5752 = _Cell(value_5751)
                _roots.operands[-1].append(value_5752)
                value_5753 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5744, value_5745, value_5746, value_5747, value_5748, value_5749, value_5752)
                _roots.operands[-1].append(value_5753)
                value_5754 = _Cell(value_5753)
                _roots.operands[-1].append(value_5754)
                value_5755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5755)
                value_5756 = _Cell(value_5755)
                _roots.operands[-1].append(value_5756)
                with _roots.heap.scope_context:
                    try:
                        value_5757 = "archive-off-outline"
                        value_5758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5757,))
                        value_5759 = _Cell(value_5758)
                        value_5760 = "medium"
                        value_5761 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5760,))
                        value_5762 = _Cell(value_5761)
                        value_5763 = _Vector([value_5759, value_5762], 2)
                        local_t2p_l16790_3a8b9d01af_5763 = _roots.bind(_Cell(value_5763))
                    finally:
                        _roots.heap.poll()
                    value_5765 = _roots.keep(local_t2p_l16790_3a8b9d01af_5763)
                    value_5766 = _roots.keep(value_5765)
                value_5767 = _Cell(value_5766)
                _roots.operands[-1].append(value_5767)
                value_5768 = _Cell("productIcon")
                _roots.operands[-1].append(value_5768)
                value_5769 = _Cell(True)
                _roots.operands[-1].append(value_5769)
                value_5770 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5754, value_5756, value_5767, value_5768, value_5769)
                _roots.operands[-1].append(value_5770)
                value_5771 = _Cell(value_5770)
                _roots.operands[-1].append(value_5771)
                value_5772 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5743, value_5771)
            with _roots.heap.statement_context:
                value_5773 = state.global_packages_client_ui_primitives_src_icons__27fe99ff13.get()
                _roots.operands[-1].append(value_5773)
                value_5774 = _Cell(value_5773)
                _roots.operands[-1].append(value_5774)
                value_5775 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5775)
                value_5776 = _Cell("productIcon")
                _roots.operands[-1].append(value_5776)
                value_5777 = _Cell(2.0)
                _roots.operands[-1].append(value_5777)
                value_5778 = _Cell("")
                _roots.operands[-1].append(value_5778)
                value_5779 = _Cell(True)
                _roots.operands[-1].append(value_5779)
                value_5780 = _Cell(True)
                _roots.operands[-1].append(value_5780)
                def value_5781():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5781()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5782 = _roots.keep(value_5781())
                value_5783 = _Cell(value_5782)
                _roots.operands[-1].append(value_5783)
                value_5784 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5775, value_5776, value_5777, value_5778, value_5779, value_5780, value_5783)
                _roots.operands[-1].append(value_5784)
                value_5785 = _Cell(value_5784)
                _roots.operands[-1].append(value_5785)
                value_5786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5786)
                value_5787 = _Cell(value_5786)
                _roots.operands[-1].append(value_5787)
                with _roots.heap.scope_context:
                    try:
                        value_5788 = "archive-check-outline"
                        value_5789 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5788,))
                        value_5790 = _Cell(value_5789)
                        value_5791 = "regular"
                        value_5792 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5791,))
                        value_5793 = _Cell(value_5792)
                        value_5794 = _Vector([value_5790, value_5793], 2)
                        local_t2p_l16791_f7b195a4fe_5794 = _roots.bind(_Cell(value_5794))
                    finally:
                        _roots.heap.poll()
                    value_5796 = _roots.keep(local_t2p_l16791_f7b195a4fe_5794)
                    value_5797 = _roots.keep(value_5796)
                value_5798 = _Cell(value_5797)
                _roots.operands[-1].append(value_5798)
                value_5799 = _Cell("productIcon")
                _roots.operands[-1].append(value_5799)
                value_5800 = _Cell(True)
                _roots.operands[-1].append(value_5800)
                value_5801 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5785, value_5787, value_5798, value_5799, value_5800)
                _roots.operands[-1].append(value_5801)
                value_5802 = _Cell(value_5801)
                _roots.operands[-1].append(value_5802)
                value_5803 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5774, value_5802)
            with _roots.heap.statement_context:
                value_5804 = state.global_packages_client_ui_primitives_src_icons__41ed3c051f.get()
                _roots.operands[-1].append(value_5804)
                value_5805 = _Cell(value_5804)
                _roots.operands[-1].append(value_5805)
                value_5806 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5806)
                value_5807 = _Cell("productIcon")
                _roots.operands[-1].append(value_5807)
                value_5808 = _Cell(2.0)
                _roots.operands[-1].append(value_5808)
                value_5809 = _Cell("")
                _roots.operands[-1].append(value_5809)
                value_5810 = _Cell(True)
                _roots.operands[-1].append(value_5810)
                value_5811 = _Cell(True)
                _roots.operands[-1].append(value_5811)
                def value_5812():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5812()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5813 = _roots.keep(value_5812())
                value_5814 = _Cell(value_5813)
                _roots.operands[-1].append(value_5814)
                value_5815 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5806, value_5807, value_5808, value_5809, value_5810, value_5811, value_5814)
                _roots.operands[-1].append(value_5815)
                value_5816 = _Cell(value_5815)
                _roots.operands[-1].append(value_5816)
                value_5817 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5817)
                value_5818 = _Cell(value_5817)
                _roots.operands[-1].append(value_5818)
                with _roots.heap.scope_context:
                    try:
                        value_5819 = "archive-check-outline"
                        value_5820 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5819,))
                        value_5821 = _Cell(value_5820)
                        value_5822 = "medium"
                        value_5823 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5822,))
                        value_5824 = _Cell(value_5823)
                        value_5825 = _Vector([value_5821, value_5824], 2)
                        local_t2p_l16792_e5de8440d6_5825 = _roots.bind(_Cell(value_5825))
                    finally:
                        _roots.heap.poll()
                    value_5827 = _roots.keep(local_t2p_l16792_e5de8440d6_5825)
                    value_5828 = _roots.keep(value_5827)
                value_5829 = _Cell(value_5828)
                _roots.operands[-1].append(value_5829)
                value_5830 = _Cell("productIcon")
                _roots.operands[-1].append(value_5830)
                value_5831 = _Cell(True)
                _roots.operands[-1].append(value_5831)
                value_5832 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5816, value_5818, value_5829, value_5830, value_5831)
                _roots.operands[-1].append(value_5832)
                value_5833 = _Cell(value_5832)
                _roots.operands[-1].append(value_5833)
                value_5834 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5805, value_5833)
            with _roots.heap.statement_context:
                value_5835 = state.global_packages_client_ui_primitives_src_icons__40eb001825.get()
                _roots.operands[-1].append(value_5835)
                value_5836 = _Cell(value_5835)
                _roots.operands[-1].append(value_5836)
                value_5837 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5837)
                value_5838 = _Cell("productIcon")
                _roots.operands[-1].append(value_5838)
                value_5839 = _Cell(2.0)
                _roots.operands[-1].append(value_5839)
                value_5840 = _Cell("")
                _roots.operands[-1].append(value_5840)
                value_5841 = _Cell(True)
                _roots.operands[-1].append(value_5841)
                value_5842 = _Cell(True)
                _roots.operands[-1].append(value_5842)
                def value_5843():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5843()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5844 = _roots.keep(value_5843())
                value_5845 = _Cell(value_5844)
                _roots.operands[-1].append(value_5845)
                value_5846 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5837, value_5838, value_5839, value_5840, value_5841, value_5842, value_5845)
                _roots.operands[-1].append(value_5846)
                value_5847 = _Cell(value_5846)
                _roots.operands[-1].append(value_5847)
                value_5848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5848)
                value_5849 = _Cell(value_5848)
                _roots.operands[-1].append(value_5849)
                with _roots.heap.scope_context:
                    try:
                        value_5850 = "sliders-two-outline"
                        value_5851 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5850,))
                        value_5852 = _Cell(value_5851)
                        value_5853 = "regular"
                        value_5854 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5853,))
                        value_5855 = _Cell(value_5854)
                        value_5856 = _Vector([value_5852, value_5855], 2)
                        local_t2p_l16793_819436adbc_5856 = _roots.bind(_Cell(value_5856))
                    finally:
                        _roots.heap.poll()
                    value_5858 = _roots.keep(local_t2p_l16793_819436adbc_5856)
                    value_5859 = _roots.keep(value_5858)
                value_5860 = _Cell(value_5859)
                _roots.operands[-1].append(value_5860)
                value_5861 = _Cell("productIcon")
                _roots.operands[-1].append(value_5861)
                value_5862 = _Cell(True)
                _roots.operands[-1].append(value_5862)
                value_5863 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5847, value_5849, value_5860, value_5861, value_5862)
                _roots.operands[-1].append(value_5863)
                value_5864 = _Cell(value_5863)
                _roots.operands[-1].append(value_5864)
                value_5865 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5836, value_5864)
            with _roots.heap.statement_context:
                value_5866 = state.global_packages_client_ui_primitives_src_icons__f489be4e6e.get()
                _roots.operands[-1].append(value_5866)
                value_5867 = _Cell(value_5866)
                _roots.operands[-1].append(value_5867)
                value_5868 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5868)
                value_5869 = _Cell("productIcon")
                _roots.operands[-1].append(value_5869)
                value_5870 = _Cell(2.0)
                _roots.operands[-1].append(value_5870)
                value_5871 = _Cell("")
                _roots.operands[-1].append(value_5871)
                value_5872 = _Cell(True)
                _roots.operands[-1].append(value_5872)
                value_5873 = _Cell(True)
                _roots.operands[-1].append(value_5873)
                def value_5874():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5874()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5875 = _roots.keep(value_5874())
                value_5876 = _Cell(value_5875)
                _roots.operands[-1].append(value_5876)
                value_5877 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5868, value_5869, value_5870, value_5871, value_5872, value_5873, value_5876)
                _roots.operands[-1].append(value_5877)
                value_5878 = _Cell(value_5877)
                _roots.operands[-1].append(value_5878)
                value_5879 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5879)
                value_5880 = _Cell(value_5879)
                _roots.operands[-1].append(value_5880)
                with _roots.heap.scope_context:
                    try:
                        value_5881 = "sliders-two-outline"
                        value_5882 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5881,))
                        value_5883 = _Cell(value_5882)
                        value_5884 = "medium"
                        value_5885 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5884,))
                        value_5886 = _Cell(value_5885)
                        value_5887 = _Vector([value_5883, value_5886], 2)
                        local_t2p_l16794_c018dc3e45_5887 = _roots.bind(_Cell(value_5887))
                    finally:
                        _roots.heap.poll()
                    value_5889 = _roots.keep(local_t2p_l16794_c018dc3e45_5887)
                    value_5890 = _roots.keep(value_5889)
                value_5891 = _Cell(value_5890)
                _roots.operands[-1].append(value_5891)
                value_5892 = _Cell("productIcon")
                _roots.operands[-1].append(value_5892)
                value_5893 = _Cell(True)
                _roots.operands[-1].append(value_5893)
                value_5894 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5878, value_5880, value_5891, value_5892, value_5893)
                _roots.operands[-1].append(value_5894)
                value_5895 = _Cell(value_5894)
                _roots.operands[-1].append(value_5895)
                value_5896 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5867, value_5895)
            with _roots.heap.statement_context:
                value_5897 = state.global_packages_client_ui_primitives_src_icons__61959cd608.get()
                _roots.operands[-1].append(value_5897)
                value_5898 = _Cell(value_5897)
                _roots.operands[-1].append(value_5898)
                value_5899 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5899)
                value_5900 = _Cell("productIcon")
                _roots.operands[-1].append(value_5900)
                value_5901 = _Cell(2.0)
                _roots.operands[-1].append(value_5901)
                value_5902 = _Cell("")
                _roots.operands[-1].append(value_5902)
                value_5903 = _Cell(True)
                _roots.operands[-1].append(value_5903)
                value_5904 = _Cell(True)
                _roots.operands[-1].append(value_5904)
                def value_5905():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5905()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5906 = _roots.keep(value_5905())
                value_5907 = _Cell(value_5906)
                _roots.operands[-1].append(value_5907)
                value_5908 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5899, value_5900, value_5901, value_5902, value_5903, value_5904, value_5907)
                _roots.operands[-1].append(value_5908)
                value_5909 = _Cell(value_5908)
                _roots.operands[-1].append(value_5909)
                value_5910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5910)
                value_5911 = _Cell(value_5910)
                _roots.operands[-1].append(value_5911)
                with _roots.heap.scope_context:
                    try:
                        value_5912 = "microphone-outline"
                        value_5913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5912,))
                        value_5914 = _Cell(value_5913)
                        value_5915 = "regular"
                        value_5916 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5915,))
                        value_5917 = _Cell(value_5916)
                        value_5918 = _Vector([value_5914, value_5917], 2)
                        local_t2p_l16795_0c186441c9_5918 = _roots.bind(_Cell(value_5918))
                    finally:
                        _roots.heap.poll()
                    value_5920 = _roots.keep(local_t2p_l16795_0c186441c9_5918)
                    value_5921 = _roots.keep(value_5920)
                value_5922 = _Cell(value_5921)
                _roots.operands[-1].append(value_5922)
                value_5923 = _Cell("productIcon")
                _roots.operands[-1].append(value_5923)
                value_5924 = _Cell(True)
                _roots.operands[-1].append(value_5924)
                value_5925 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5909, value_5911, value_5922, value_5923, value_5924)
                _roots.operands[-1].append(value_5925)
                value_5926 = _Cell(value_5925)
                _roots.operands[-1].append(value_5926)
                value_5927 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5898, value_5926)
            with _roots.heap.statement_context:
                value_5928 = state.global_packages_client_ui_primitives_src_icons__1c47f9c7ac.get()
                _roots.operands[-1].append(value_5928)
                value_5929 = _Cell(value_5928)
                _roots.operands[-1].append(value_5929)
                value_5930 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_5930)
                value_5931 = _Cell("productIcon")
                _roots.operands[-1].append(value_5931)
                value_5932 = _Cell(2.0)
                _roots.operands[-1].append(value_5932)
                value_5933 = _Cell("")
                _roots.operands[-1].append(value_5933)
                value_5934 = _Cell(True)
                _roots.operands[-1].append(value_5934)
                value_5935 = _Cell(True)
                _roots.operands[-1].append(value_5935)
                def value_5936():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5936()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_5937 = _roots.keep(value_5936())
                value_5938 = _Cell(value_5937)
                _roots.operands[-1].append(value_5938)
                value_5939 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5930, value_5931, value_5932, value_5933, value_5934, value_5935, value_5938)
                _roots.operands[-1].append(value_5939)
                value_5940 = _Cell(value_5939)
                _roots.operands[-1].append(value_5940)
                value_5941 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5941)
                value_5942 = _Cell(value_5941)
                _roots.operands[-1].append(value_5942)
                with _roots.heap.scope_context:
                    try:
                        value_5943 = "microphone-outline"
                        value_5944 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5943,))
                        value_5945 = _Cell(value_5944)
                        value_5946 = "medium"
                        value_5947 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5946,))
                        value_5948 = _Cell(value_5947)
                        value_5949 = _Vector([value_5945, value_5948], 2)
                        local_t2p_l16796_fd9570c938_5949 = _roots.bind(_Cell(value_5949))
                    finally:
                        _roots.heap.poll()
                    value_5951 = _roots.keep(local_t2p_l16796_fd9570c938_5949)
                    value_5952 = _roots.keep(value_5951)
                value_5953 = _Cell(value_5952)
                _roots.operands[-1].append(value_5953)
                value_5954 = _Cell("productIcon")
                _roots.operands[-1].append(value_5954)
                value_5955 = _Cell(True)
                _roots.operands[-1].append(value_5955)
                value_5956 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5940, value_5942, value_5953, value_5954, value_5955)
                _roots.operands[-1].append(value_5956)
                value_5957 = _Cell(value_5956)
                _roots.operands[-1].append(value_5957)
                value_5958 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5929, value_5957)
            with _roots.heap.statement_context:
                value_5959 = state.global_packages_client_ui_primitives_src_icons__ee64768df8.get()
                _roots.operands[-1].append(value_5959)
                value_5960 = _Cell(value_5959)
                _roots.operands[-1].append(value_5960)
                value_5961 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:29312")
                _roots.operands[-1].append(value_5961)
                value_5962 = _Cell("appsAddIcon")
                _roots.operands[-1].append(value_5962)
                value_5963 = _Cell(1.0)
                _roots.operands[-1].append(value_5963)
                value_5964 = _Cell("")
                _roots.operands[-1].append(value_5964)
                value_5965 = _Cell(True)
                _roots.operands[-1].append(value_5965)
                value_5966 = _Cell(True)
                _roots.operands[-1].append(value_5966)
                def value_5967():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__6b6b599128(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5967()
                    return _Function(unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__6b6b599128, invoke, clone, state._function_code(unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__6b6b599128), (state, ))
                value_5968 = _roots.keep(value_5967())
                value_5969 = _Cell(value_5968)
                _roots.operands[-1].append(value_5969)
                value_5970 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5961, value_5962, value_5963, value_5964, value_5965, value_5966, value_5969)
                _roots.operands[-1].append(value_5970)
                value_5971 = _Cell(value_5970)
                _roots.operands[-1].append(value_5971)
                value_5972 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5972)
                value_5973 = _Cell(value_5972)
                _roots.operands[-1].append(value_5973)
                with _roots.heap.scope_context:
                    try:
                        value_5974 = "regular"
                        value_5975 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_5974,))
                        value_5976 = _Cell(value_5975)
                        value_5977 = _Vector([value_5976], 1)
                        local_t2p_l16797_e0b6a619d4_5977 = _roots.bind(_Cell(value_5977))
                    finally:
                        _roots.heap.poll()
                    value_5979 = _roots.keep(local_t2p_l16797_e0b6a619d4_5977)
                    value_5980 = _roots.keep(value_5979)
                value_5981 = _Cell(value_5980)
                _roots.operands[-1].append(value_5981)
                value_5982 = _Cell("appsAddIcon")
                _roots.operands[-1].append(value_5982)
                value_5983 = _Cell(True)
                _roots.operands[-1].append(value_5983)
                value_5984 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5971, value_5973, value_5981, value_5982, value_5983)
                _roots.operands[-1].append(value_5984)
                value_5985 = _Cell(value_5984)
                _roots.operands[-1].append(value_5985)
                value_5986 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5960, value_5985)
            with _roots.heap.statement_context:
                value_5987 = state.global_packages_client_ui_primitives_src_icons__855dcbb2d9.get()
                _roots.operands[-1].append(value_5987)
                value_5988 = _Cell(value_5987)
                _roots.operands[-1].append(value_5988)
                value_5989 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:29312")
                _roots.operands[-1].append(value_5989)
                value_5990 = _Cell("appsAddIcon")
                _roots.operands[-1].append(value_5990)
                value_5991 = _Cell(1.0)
                _roots.operands[-1].append(value_5991)
                value_5992 = _Cell("")
                _roots.operands[-1].append(value_5992)
                value_5993 = _Cell(True)
                _roots.operands[-1].append(value_5993)
                value_5994 = _Cell(True)
                _roots.operands[-1].append(value_5994)
                def value_5995():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__6b6b599128(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_5995()
                    return _Function(unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__6b6b599128, invoke, clone, state._function_code(unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__6b6b599128), (state, ))
                value_5996 = _roots.keep(value_5995())
                value_5997 = _Cell(value_5996)
                _roots.operands[-1].append(value_5997)
                value_5998 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5989, value_5990, value_5991, value_5992, value_5993, value_5994, value_5997)
                _roots.operands[-1].append(value_5998)
                value_5999 = _Cell(value_5998)
                _roots.operands[-1].append(value_5999)
                value_6000 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_6000)
                value_6001 = _Cell(value_6000)
                _roots.operands[-1].append(value_6001)
                with _roots.heap.scope_context:
                    try:
                        value_6002 = "medium"
                        value_6003 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_6002,))
                        value_6004 = _Cell(value_6003)
                        value_6005 = _Vector([value_6004], 1)
                        local_t2p_l16798_9a4aa20cd4_6005 = _roots.bind(_Cell(value_6005))
                    finally:
                        _roots.heap.poll()
                    value_6007 = _roots.keep(local_t2p_l16798_9a4aa20cd4_6005)
                    value_6008 = _roots.keep(value_6007)
                value_6009 = _Cell(value_6008)
                _roots.operands[-1].append(value_6009)
                value_6010 = _Cell("appsAddIcon")
                _roots.operands[-1].append(value_6010)
                value_6011 = _Cell(True)
                _roots.operands[-1].append(value_6011)
                value_6012 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_5999, value_6001, value_6009, value_6010, value_6011)
                _roots.operands[-1].append(value_6012)
                value_6013 = _Cell(value_6012)
                _roots.operands[-1].append(value_6013)
                value_6014 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_5988, value_6013)
            with _roots.heap.statement_context:
                value_6015 = state.global_packages_client_ui_primitives_src_icons__b5cdb0a660.get()
                _roots.operands[-1].append(value_6015)
                value_6016 = _Cell(value_6015)
                _roots.operands[-1].append(value_6016)
                value_6017 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_6017)
                value_6018 = _Cell("productIcon")
                _roots.operands[-1].append(value_6018)
                value_6019 = _Cell(2.0)
                _roots.operands[-1].append(value_6019)
                value_6020 = _Cell("")
                _roots.operands[-1].append(value_6020)
                value_6021 = _Cell(True)
                _roots.operands[-1].append(value_6021)
                value_6022 = _Cell(True)
                _roots.operands[-1].append(value_6022)
                def value_6023():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_6023()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_6024 = _roots.keep(value_6023())
                value_6025 = _Cell(value_6024)
                _roots.operands[-1].append(value_6025)
                value_6026 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_6017, value_6018, value_6019, value_6020, value_6021, value_6022, value_6025)
                _roots.operands[-1].append(value_6026)
                value_6027 = _Cell(value_6026)
                _roots.operands[-1].append(value_6027)
                value_6028 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_6028)
                value_6029 = _Cell(value_6028)
                _roots.operands[-1].append(value_6029)
                with _roots.heap.scope_context:
                    try:
                        value_6030 = "save-outline"
                        value_6031 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_6030,))
                        value_6032 = _Cell(value_6031)
                        value_6033 = "regular"
                        value_6034 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_6033,))
                        value_6035 = _Cell(value_6034)
                        value_6036 = _Vector([value_6032, value_6035], 2)
                        local_t2p_l16799_817bfa63ee_6036 = _roots.bind(_Cell(value_6036))
                    finally:
                        _roots.heap.poll()
                    value_6038 = _roots.keep(local_t2p_l16799_817bfa63ee_6036)
                    value_6039 = _roots.keep(value_6038)
                value_6040 = _Cell(value_6039)
                _roots.operands[-1].append(value_6040)
                value_6041 = _Cell("productIcon")
                _roots.operands[-1].append(value_6041)
                value_6042 = _Cell(True)
                _roots.operands[-1].append(value_6042)
                value_6043 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_6027, value_6029, value_6040, value_6041, value_6042)
                _roots.operands[-1].append(value_6043)
                value_6044 = _Cell(value_6043)
                _roots.operands[-1].append(value_6044)
                value_6045 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_6016, value_6044)
            with _roots.heap.statement_context:
                value_6046 = state.global_packages_client_ui_primitives_src_icons__90aa073cfe.get()
                _roots.operands[-1].append(value_6046)
                value_6047 = _Cell(value_6046)
                _roots.operands[-1].append(value_6047)
                value_6048 = _Cell("packages_client_ui_primitives_src_icons_index_tsx:1012")
                _roots.operands[-1].append(value_6048)
                value_6049 = _Cell("productIcon")
                _roots.operands[-1].append(value_6049)
                value_6050 = _Cell(2.0)
                _roots.operands[-1].append(value_6050)
                value_6051 = _Cell("")
                _roots.operands[-1].append(value_6051)
                value_6052 = _Cell(True)
                _roots.operands[-1].append(value_6052)
                value_6053 = _Cell(True)
                _roots.operands[-1].append(value_6053)
                def value_6054():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_6054()
                    return _Function(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1, invoke, clone, state._function_code(unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d9968422d1), (state, ))
                value_6055 = _roots.keep(value_6054())
                value_6056 = _Cell(value_6055)
                _roots.operands[-1].append(value_6056)
                value_6057 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_6048, value_6049, value_6050, value_6051, value_6052, value_6053, value_6056)
                _roots.operands[-1].append(value_6057)
                value_6058 = _Cell(value_6057)
                _roots.operands[-1].append(value_6058)
                value_6059 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_6059)
                value_6060 = _Cell(value_6059)
                _roots.operands[-1].append(value_6060)
                with _roots.heap.scope_context:
                    try:
                        value_6061 = "save-outline"
                        value_6062 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_6061,))
                        value_6063 = _Cell(value_6062)
                        value_6064 = "medium"
                        value_6065 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_6064,))
                        value_6066 = _Cell(value_6065)
                        value_6067 = _Vector([value_6063, value_6066], 2)
                        local_t2p_l16800_ae4a87772a_6067 = _roots.bind(_Cell(value_6067))
                    finally:
                        _roots.heap.poll()
                    value_6069 = _roots.keep(local_t2p_l16800_ae4a87772a_6067)
                    value_6070 = _roots.keep(value_6069)
                value_6071 = _Cell(value_6070)
                _roots.operands[-1].append(value_6071)
                value_6072 = _Cell("productIcon")
                _roots.operands[-1].append(value_6072)
                value_6073 = _Cell(True)
                _roots.operands[-1].append(value_6073)
                value_6074 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_6058, value_6060, value_6071, value_6072, value_6073)
                _roots.operands[-1].append(value_6074)
                value_6075 = _Cell(value_6074)
                _roots.operands[-1].append(value_6075)
                value_6076 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_6047, value_6075)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__73c51e20bf = False
def fn_packages_client_ui_primitives_src_icons__73c51e20bf(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__73c51e20bf"
    global _linked_fn_packages_client_ui_primitives_src_icons__73c51e20bf, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__73c51e20bf:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__73c51e20bf = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__bc974b611d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__ceb9541ca8 = False
def fn_packages_client_ui_primitives_src_icons__ceb9541ca8(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ceb9541ca8"
    global _linked_fn_packages_client_ui_primitives_src_icons__ceb9541ca8, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__ceb9541ca8:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__ceb9541ca8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__28263bc4af.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__1f7d574cec = False
def fn_packages_client_ui_primitives_src_icons__1f7d574cec(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1f7d574cec"
    global _linked_fn_packages_client_ui_primitives_src_icons__1f7d574cec, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__1f7d574cec:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__1f7d574cec = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__e79422bd82.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__3ef2cd8138 = False
def fn_packages_client_ui_primitives_src_icons__3ef2cd8138(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3ef2cd8138"
    global _linked_fn_packages_client_ui_primitives_src_icons__3ef2cd8138, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__3ef2cd8138:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__3ef2cd8138 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__2bb94e7889.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__fe6d8a911b = False
def fn_packages_client_ui_primitives_src_icons__fe6d8a911b(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__fe6d8a911b"
    global _linked_fn_packages_client_ui_primitives_src_icons__fe6d8a911b, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__fe6d8a911b:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__fe6d8a911b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__bd51bbdb05.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__6e7591c100 = False
def fn_packages_client_ui_primitives_src_icons__6e7591c100(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6e7591c100"
    global _linked_fn_packages_client_ui_primitives_src_icons__6e7591c100, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__6e7591c100:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__6e7591c100 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__185fb77996.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__66645b2374 = False
def fn_packages_client_ui_primitives_src_icons__66645b2374(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__66645b2374"
    global _linked_fn_packages_client_ui_primitives_src_icons__66645b2374, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__66645b2374:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__66645b2374 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__1d838e0a9d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__1662418f2f = False
def fn_packages_client_ui_primitives_src_icons__1662418f2f(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1662418f2f"
    global _linked_fn_packages_client_ui_primitives_src_icons__1662418f2f, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__1662418f2f:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__1662418f2f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__a85d54bb6f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__c6f4d76733 = False
def fn_packages_client_ui_primitives_src_icons__c6f4d76733(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c6f4d76733"
    global _linked_fn_packages_client_ui_primitives_src_icons__c6f4d76733, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__c6f4d76733:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__c6f4d76733 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__48b7d5192b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__9217f05851 = False
def fn_packages_client_ui_primitives_src_icons__9217f05851(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__9217f05851"
    global _linked_fn_packages_client_ui_primitives_src_icons__9217f05851, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__9217f05851:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__9217f05851 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__0ca84e55eb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__dc9e615797 = False
def fn_packages_client_ui_primitives_src_icons__dc9e615797(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__dc9e615797"
    global _linked_fn_packages_client_ui_primitives_src_icons__dc9e615797, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__dc9e615797:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__dc9e615797 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__88bb6cddc3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__2494dbe915 = False
def fn_packages_client_ui_primitives_src_icons__2494dbe915(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2494dbe915"
    global _linked_fn_packages_client_ui_primitives_src_icons__2494dbe915, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__2494dbe915:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__2494dbe915 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__762d7a0a95.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__e8fcb6ce6d = False
def fn_packages_client_ui_primitives_src_icons__e8fcb6ce6d(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e8fcb6ce6d"
    global _linked_fn_packages_client_ui_primitives_src_icons__e8fcb6ce6d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__e8fcb6ce6d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__e8fcb6ce6d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconGlobeOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e362ce5520 = False
def fn_packages_client_ui_primitives_src_icons__e362ce5520(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e362ce5520"
    global _linked_fn_packages_client_ui_primitives_src_icons__e362ce5520, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__e362ce5520:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__e362ce5520 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconCloseFillMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__938aa000f1 = False
def fn_packages_client_ui_primitives_src_icons__938aa000f1(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__938aa000f1"
    global _linked_fn_packages_client_ui_primitives_src_icons__938aa000f1, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__938aa000f1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__938aa000f1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconBrowseOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__95d9dbe237 = False
def fn_packages_client_ui_primitives_src_icons__95d9dbe237(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__95d9dbe237"
    global _linked_fn_packages_client_ui_primitives_src_icons__95d9dbe237, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__95d9dbe237:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__95d9dbe237 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconLinkOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5d20ddac87 = False
def fn_packages_client_ui_primitives_src_icons__5d20ddac87(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5d20ddac87"
    global _linked_fn_packages_client_ui_primitives_src_icons__5d20ddac87, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__5d20ddac87:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__5d20ddac87 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconCheckCircleFillMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__ab30922578 = False
def fn_packages_client_ui_primitives_src_icons__ab30922578(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ab30922578"
    global _linked_fn_packages_client_ui_primitives_src_icons__ab30922578, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__ab30922578:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__ab30922578 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconChecklistOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4ff7a2a790 = False
def fn_packages_client_ui_primitives_src_icons__4ff7a2a790(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4ff7a2a790"
    global _linked_fn_packages_client_ui_primitives_src_icons__4ff7a2a790, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__4ff7a2a790:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__4ff7a2a790 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconSkillOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__30de8bad3e = False
def fn_packages_client_ui_primitives_src_icons__30de8bad3e(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__30de8bad3e"
    global _linked_fn_packages_client_ui_primitives_src_icons__30de8bad3e, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__30de8bad3e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__30de8bad3e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconShieldOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1bf93f9624 = False
def fn_packages_client_ui_primitives_src_icons__1bf93f9624(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1bf93f9624"
    global _linked_fn_packages_client_ui_primitives_src_icons__1bf93f9624, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__1bf93f9624:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__1bf93f9624 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPinFillMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__be97198301 = False
def fn_packages_client_ui_primitives_src_icons__be97198301(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__be97198301"
    global _linked_fn_packages_client_ui_primitives_src_icons__be97198301, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__be97198301:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__be97198301 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconChevronsUpDownOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__960fc79377 = False
def fn_packages_client_ui_primitives_src_icons__960fc79377(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__960fc79377"
    global _linked_fn_packages_client_ui_primitives_src_icons__960fc79377, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__960fc79377:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__960fc79377 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconMicrophoneOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__fbdcbde210 = False
def fn_packages_client_ui_primitives_src_icons__fbdcbde210(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__fbdcbde210"
    global _linked_fn_packages_client_ui_primitives_src_icons__fbdcbde210, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__fbdcbde210:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__fbdcbde210 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconSaveOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__129a9a52e7 = False
def fn_packages_client_ui_primitives_src_icons__129a9a52e7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__129a9a52e7"
    global _linked_fn_packages_client_ui_primitives_src_icons__129a9a52e7, unit_3cdd0762b0a2
    if not _linked_fn_packages_client_ui_primitives_src_icons__129a9a52e7:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_7 as unit_3cdd0762b0a2
        _linked_fn_packages_client_ui_primitives_src_icons__129a9a52e7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__eb9ca2a1d5(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__9fe30d11e8 = False
def fn_packages_client_ui_primitives_src_icons__9fe30d11e8(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__9fe30d11e8"
    global _linked_fn_packages_client_ui_primitives_src_icons__9fe30d11e8, unit_f9d988191924
    if not _linked_fn_packages_client_ui_primitives_src_icons__9fe30d11e8:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_1 as unit_f9d988191924
        _linked_fn_packages_client_ui_primitives_src_icons__9fe30d11e8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__610f59b0c9(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0a0ef27235 = False
def fn_packages_client_ui_primitives_src_icons__0a0ef27235(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0a0ef27235"
    global _linked_fn_packages_client_ui_primitives_src_icons__0a0ef27235, unit_c29b699827ba
    if not _linked_fn_packages_client_ui_primitives_src_icons__0a0ef27235:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_a as unit_c29b699827ba
        _linked_fn_packages_client_ui_primitives_src_icons__0a0ef27235 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__6b2d1e82c7(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2b2033b27e = False
def fn_packages_client_ui_primitives_src_icons__2b2033b27e(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2b2033b27e"
    global _linked_fn_packages_client_ui_primitives_src_icons__2b2033b27e, unit_c18252fdf5c8
    if not _linked_fn_packages_client_ui_primitives_src_icons__2b2033b27e:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_9 as unit_c18252fdf5c8
        _linked_fn_packages_client_ui_primitives_src_icons__2b2033b27e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__d541fdcabe(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0ba0d50c5c = False
def fn_packages_client_ui_primitives_src_icons__0ba0d50c5c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0ba0d50c5c"
    global _linked_fn_packages_client_ui_primitives_src_icons__0ba0d50c5c, unit_e0efbffcbf9d
    if not _linked_fn_packages_client_ui_primitives_src_icons__0ba0d50c5c:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
        _linked_fn_packages_client_ui_primitives_src_icons__0ba0d50c5c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__595536bd83(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__438d0888aa = False
def fn_packages_client_ui_primitives_src_icons__438d0888aa(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__438d0888aa"
    global _linked_fn_packages_client_ui_primitives_src_icons__438d0888aa, unit_51fbe2345311
    if not _linked_fn_packages_client_ui_primitives_src_icons__438d0888aa:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_e as unit_51fbe2345311
        _linked_fn_packages_client_ui_primitives_src_icons__438d0888aa = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_51fbe2345311.fn_packages_client_ui_primitives_src_icons__609eb3ad2e(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a91ffca476 = False
def fn_packages_client_ui_primitives_src_icons__a91ffca476(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a91ffca476"
    global _linked_fn_packages_client_ui_primitives_src_icons__a91ffca476, unit_d720db95867d
    if not _linked_fn_packages_client_ui_primitives_src_icons__a91ffca476:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_8 as unit_d720db95867d
        _linked_fn_packages_client_ui_primitives_src_icons__a91ffca476 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__b20a12cdb6(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__998896b5d9 = False
def fn_packages_client_ui_primitives_src_icons__998896b5d9(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__998896b5d9"
    global _linked_fn_packages_client_ui_primitives_src_icons__998896b5d9, unit_2d850822fe1e
    if not _linked_fn_packages_client_ui_primitives_src_icons__998896b5d9:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_0 as unit_2d850822fe1e
        _linked_fn_packages_client_ui_primitives_src_icons__998896b5d9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__01bfaedd8b(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__db96fbbd6c = False
def fn_packages_client_ui_primitives_src_icons__db96fbbd6c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__db96fbbd6c"
    global _linked_fn_packages_client_ui_primitives_src_icons__db96fbbd6c, unit_160d15c33710
    if not _linked_fn_packages_client_ui_primitives_src_icons__db96fbbd6c:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_3 as unit_160d15c33710
        _linked_fn_packages_client_ui_primitives_src_icons__db96fbbd6c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__e531e1a96b(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c408647008 = False
def fn_packages_client_ui_primitives_src_icons__c408647008(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c408647008"
    global _linked_fn_packages_client_ui_primitives_src_icons__c408647008, unit_c18252fdf5c8
    if not _linked_fn_packages_client_ui_primitives_src_icons__c408647008:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_9 as unit_c18252fdf5c8
        _linked_fn_packages_client_ui_primitives_src_icons__c408647008 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__7acc2af2f1(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4ccc18d95d = False
def fn_packages_client_ui_primitives_src_icons__4ccc18d95d(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4ccc18d95d"
    global _linked_fn_packages_client_ui_primitives_src_icons__4ccc18d95d, unit_33c21925dadd
    if not _linked_fn_packages_client_ui_primitives_src_icons__4ccc18d95d:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_d as unit_33c21925dadd
        _linked_fn_packages_client_ui_primitives_src_icons__4ccc18d95d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__1f36979cbd(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2a39e5f7ef = False
def fn_packages_client_ui_primitives_src_icons__2a39e5f7ef(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2a39e5f7ef"
    global _linked_fn_packages_client_ui_primitives_src_icons__2a39e5f7ef, unit_c18252fdf5c8
    if not _linked_fn_packages_client_ui_primitives_src_icons__2a39e5f7ef:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_9 as unit_c18252fdf5c8
        _linked_fn_packages_client_ui_primitives_src_icons__2a39e5f7ef = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__82fd7360b4(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__cd3954fb71 = False
def fn_packages_client_ui_primitives_src_icons__cd3954fb71(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__cd3954fb71"
    global _linked_fn_packages_client_ui_primitives_src_icons__cd3954fb71, unit_c18252fdf5c8
    if not _linked_fn_packages_client_ui_primitives_src_icons__cd3954fb71:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_9 as unit_c18252fdf5c8
        _linked_fn_packages_client_ui_primitives_src_icons__cd3954fb71 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__3c16b2c11d(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__16a3bec0a6 = False
def fn_packages_client_ui_primitives_src_icons__16a3bec0a6(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__16a3bec0a6"
    global _linked_fn_packages_client_ui_primitives_src_icons__16a3bec0a6, unit_428c4b5d13d2
    if not _linked_fn_packages_client_ui_primitives_src_icons__16a3bec0a6:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_4 as unit_428c4b5d13d2
        _linked_fn_packages_client_ui_primitives_src_icons__16a3bec0a6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__7ec94606cf(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_icons__f6edd888b7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f6edd888b7"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_packages_client_ui_primitives_src_icons__1bf93f9624(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
