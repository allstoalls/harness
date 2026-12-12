# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_56a8537d7f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_56a8537d7f(state, local_t2p_l21246_bbeed984c3_0, local_t2p_l21247_dfc0e56c00_1, local_t2p_l21248_03980d0e95_2, local_t2p_l21249_d9a307691d_3, local_t2p_l21250_7eeaa0a6d0_4, local_t2p_l21251_246a3722a8_5):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_56a8537d7f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_56a8537d7f, unit_232313f05355, unit_4ee3817c82d0, unit_7b3fe7ddb961, unit_851cbb19034b, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_afd21d0d0bfb, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_56a8537d7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_56a8537d7f = True
    with state._heap.frame(state, (local_t2p_l21246_bbeed984c3_0, local_t2p_l21247_dfc0e56c00_1, local_t2p_l21248_03980d0e95_2, local_t2p_l21249_d9a307691d_3, local_t2p_l21250_7eeaa0a6d0_4, local_t2p_l21251_246a3722a8_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("advice")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l21252_e999526c43_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = _Cell("report")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l21253_e6a8768a07_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = _Cell("tail")
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(False)
                _roots.operands[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l21254_589f0c1b70_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = _Cell("budget")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(False)
                _roots.operands[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                local_t2p_l21255_7b4a16ac4f_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = _Cell("shortened")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(False)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l21256_931b4727fa_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l21252_e999526c43_9.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l21250_7eeaa0a6d0_4.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("startupReinstallAdvice")
                _roots.operands[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_31, value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_34)
                value_36 = "\n\n" + value_35
                value_37 = value_36 + ""
                value_38 = value_37
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_38,))
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_28, value_40)
            with _roots.heap.statement_context:
                value_42 = local_t2p_l21253_e6a8768a07_13.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("t2p_main_apps_desktop_src_fatal_recovery_ts:2113")
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("reportLine")
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(2.0)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell("")
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(True)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(True)
                _roots.operands[-1].append(value_49)
                def value_50():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_50()
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_cf0a781a80), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_44, value_45, value_46, value_47, value_48, value_49, value_52)
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                with _roots.heap.scope_context:
                    try:
                        value_57 = local_t2p_l21250_7eeaa0a6d0_4.get()
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        value_59 = _Cell(value_58)
                        value_60 = local_t2p_l21251_246a3722a8_5.get()
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        value_62 = _Cell(value_61)
                        value_63 = _Vector([value_59, value_62], 2)
                        local_t2p_l21257_6ece6650b3_63 = _roots.bind(_Cell(value_63))
                    finally:
                        _roots.heap.poll()
                    value_65 = _roots.keep(local_t2p_l21257_6ece6650b3_63)
                    value_66 = _roots.keep(value_65)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell("reportLine")
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(True)
                _roots.operands[-1].append(value_69)
                value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_54, value_56, value_67, value_68, value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_43, value_71)
            with _roots.heap.statement_context:
                value_73 = local_t2p_l21254_589f0c1b70_17.get()
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_75 = local_t2p_l21249_d9a307691d_3.get()
                                        value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                                        local_t2p_l21258_9df1f14aae_76 = _roots.bind(_Cell(value_76))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_78 = local_t2p_l21258_9df1f14aae_76.get()
                                        _roots.operands[-1].append(value_78)
                                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                        _roots.operands[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _roots.operands[-1].append(value_80)
                                        value_81 = "split"
                                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_81,))
                                        _roots.operands[-1].append(value_82)
                                        value_83 = _Cell(value_82)
                                        _roots.operands[-1].append(value_83)
                                        value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_80, value_83)
                                        _roots.operands[-1].append(value_84)
                                        local_t2p_l21259_50192d5c3c_84 = _roots.bind(_Cell(value_84))
                                    with _roots.heap.statement_context:
                                        value_86 = local_t2p_l21258_9df1f14aae_76.get()
                                        _roots.operands[-1].append(value_86)
                                        value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                        _roots.operands[-1].append(value_87)
                                        value_88 = _Cell(value_87)
                                        _roots.operands[-1].append(value_88)
                                        value_89 = local_t2p_l21259_50192d5c3c_84.get()
                                        _roots.operands[-1].append(value_89)
                                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                        _roots.operands[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _roots.operands[-1].append(value_91)
                                        value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_88, value_91)
                                        _roots.operands[-1].append(value_92)
                                        local_t2p_l21260_81c7922325_92 = _roots.bind(_Cell(value_92))
                                    value_94 = local_t2p_l21260_81c7922325_92.get()
                                    _roots.operands[-1].append(value_94)
                                    value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                    _roots.operands[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _roots.operands[-1].append(value_96)
                                    value_97 = local_t2p_l21258_9df1f14aae_76.get()
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = local_t2p_l21259_50192d5c3c_84.get()
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                    _roots.operands[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _roots.operands[-1].append(value_102)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_103 = _Cell("/\\r\\n|[\\n\\r\\u2028\\u2029]/u")
                                            _roots.operands[-1].append(value_103)
                                            value_104 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_103)
                                            _roots.operands[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _roots.operands[-1].append(value_105)
                                            value_106 = _roots.keep(_Vector([value_105], 1))
                                            local_t2p_l21261_34f60a6802_106 = _roots.bind(_Cell(value_106))
                                        value_108 = _roots.keep(local_t2p_l21261_34f60a6802_106)
                                        value_109 = _roots.keep(value_108)
                                    value_110 = _Cell(value_109)
                                    _roots.operands[-1].append(value_110)
                                    value_111 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_96, value_99, value_102, value_110)
                                    _roots.operands[-1].append(value_111)
                                    value_112 = _roots.keep(value_111)
                                local_t2p_l21262_5dc23006d6_112 = _roots.bind(_Cell(value_112))
                            with _roots.heap.statement_context:
                                value_114 = local_t2p_l21262_5dc23006d6_112.get()
                                _roots.operands[-1].append(value_114)
                                value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                                _roots.operands[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _roots.operands[-1].append(value_116)
                                value_117 = "slice"
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_117,))
                                _roots.operands[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _roots.operands[-1].append(value_119)
                                value_120 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_116, value_119)
                                _roots.operands[-1].append(value_120)
                                local_t2p_l21263_093476b8c7_120 = _roots.bind(_Cell(value_120))
                            with _roots.heap.statement_context:
                                value_122 = local_t2p_l21262_5dc23006d6_112.get()
                                _roots.operands[-1].append(value_122)
                                value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                                _roots.operands[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _roots.operands[-1].append(value_124)
                                value_125 = local_t2p_l21263_093476b8c7_120.get()
                                _roots.operands[-1].append(value_125)
                                value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                                _roots.operands[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _roots.operands[-1].append(value_127)
                                value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_124, value_127)
                                _roots.operands[-1].append(value_128)
                                local_t2p_l21264_a4fd61a412_128 = _roots.bind(_Cell(value_128))
                            value_130 = local_t2p_l21264_a4fd61a412_128.get()
                            _roots.operands[-1].append(value_130)
                            value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                            _roots.operands[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _roots.operands[-1].append(value_132)
                            value_133 = local_t2p_l21262_5dc23006d6_112.get()
                            _roots.operands[-1].append(value_133)
                            value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                            _roots.operands[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _roots.operands[-1].append(value_135)
                            value_136 = local_t2p_l21263_093476b8c7_120.get()
                            _roots.operands[-1].append(value_136)
                            value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                            _roots.operands[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _roots.operands[-1].append(value_138)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_139 = state.global_t2p_main_apps_desktop_src_fatal_recovery_42351bd881.get()
                                    _roots.operands[-1].append(value_139)
                                    value_140 = _Cell(value_139)
                                    _roots.operands[-1].append(value_140)
                                    value_141 = _Cell("DETAIL_TAIL_LINES")
                                    _roots.operands[-1].append(value_141)
                                    value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_140, value_141)
                                    _roots.operands[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _roots.operands[-1].append(value_143)
                                    value_144 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_143)
                                    value_145 = _roots.keep(-(value_144))
                                    value_146 = value_145
                                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_146,))
                                    _roots.operands[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _roots.operands[-1].append(value_148)
                                    value_149 = _roots.keep(_Vector([value_148], 1))
                                    local_t2p_l21265_e4e0583227_149 = _roots.bind(_Cell(value_149))
                                value_151 = _roots.keep(local_t2p_l21265_e4e0583227_149)
                                value_152 = _roots.keep(value_151)
                            value_153 = _Cell(value_152)
                            _roots.operands[-1].append(value_153)
                            value_154 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_132, value_135, value_138, value_153)
                            _roots.operands[-1].append(value_154)
                            value_155 = _roots.keep(value_154)
                        local_t2p_l21266_b343515eb0_155 = _roots.bind(_Cell(value_155))
                    with _roots.heap.statement_context:
                        value_157 = local_t2p_l21266_b343515eb0_155.get()
                        _roots.operands[-1].append(value_157)
                        value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                        _roots.operands[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _roots.operands[-1].append(value_159)
                        value_160 = "join"
                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_160,))
                        _roots.operands[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _roots.operands[-1].append(value_162)
                        value_163 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_159, value_162)
                        _roots.operands[-1].append(value_163)
                        local_t2p_l21267_cd7c87f4e5_163 = _roots.bind(_Cell(value_163))
                    with _roots.heap.statement_context:
                        value_165 = local_t2p_l21266_b343515eb0_155.get()
                        _roots.operands[-1].append(value_165)
                        value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                        _roots.operands[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _roots.operands[-1].append(value_167)
                        value_168 = local_t2p_l21267_cd7c87f4e5_163.get()
                        _roots.operands[-1].append(value_168)
                        value_169 = _storage._copy_37f69ecb266d05(value_168, False)
                        _roots.operands[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_167, value_170)
                        _roots.operands[-1].append(value_171)
                        local_t2p_l21268_2e91c8388a_171 = _roots.bind(_Cell(value_171))
                    value_173 = local_t2p_l21268_2e91c8388a_171.get()
                    _roots.operands[-1].append(value_173)
                    value_174 = _storage._copy_37f69ecb266d05(value_173, False)
                    _roots.operands[-1].append(value_174)
                    value_175 = _Cell(value_174)
                    _roots.operands[-1].append(value_175)
                    value_176 = local_t2p_l21266_b343515eb0_155.get()
                    _roots.operands[-1].append(value_176)
                    value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                    _roots.operands[-1].append(value_177)
                    value_178 = _Cell(value_177)
                    _roots.operands[-1].append(value_178)
                    value_179 = local_t2p_l21267_cd7c87f4e5_163.get()
                    _roots.operands[-1].append(value_179)
                    value_180 = _storage._copy_37f69ecb266d05(value_179, False)
                    _roots.operands[-1].append(value_180)
                    value_181 = _Cell(value_180)
                    _roots.operands[-1].append(value_181)
                    with _roots.heap.scope_context:
                        try:
                            value_182 = "\n"
                            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_182,))
                            value_184 = _Cell(value_183)
                            value_185 = _Vector([value_184], 1)
                            local_t2p_l21269_5b785bde40_185 = _roots.bind(_Cell(value_185))
                        finally:
                            _roots.heap.poll()
                        value_187 = _roots.keep(local_t2p_l21269_5b785bde40_185)
                        value_188 = _roots.keep(value_187)
                    value_189 = _Cell(value_188)
                    _roots.operands[-1].append(value_189)
                    value_190 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_175, value_178, value_181, value_189)
                    _roots.operands[-1].append(value_190)
                    value_191 = _roots.keep(value_190)
                value_192 = _Cell(value_191)
                _roots.operands[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_74, value_192)
            with _roots.heap.statement_context:
                value_194 = local_t2p_l21255_7b4a16ac4f_21.get()
                _roots.operands[-1].append(value_194)
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                value_196 = state.global_t2p_main_apps_desktop_src_fatal_recovery_a4e45db605.get()
                _roots.operands[-1].append(value_196)
                value_197 = _Cell(value_196)
                _roots.operands[-1].append(value_197)
                value_198 = _Cell("DETAIL_BUDGET")
                _roots.operands[-1].append(value_198)
                value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_197, value_198)
                _roots.operands[-1].append(value_199)
                value_200 = _Cell(value_199)
                _roots.operands[-1].append(value_200)
                value_201 = local_t2p_l21252_e999526c43_9.get()
                _roots.operands[-1].append(value_201)
                value_202 = _Cell(value_201)
                _roots.operands[-1].append(value_202)
                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_202)
                _roots.operands[-1].append(value_203)
                value_204 = _Cell(value_203)
                _roots.operands[-1].append(value_204)
                value_205 = _Cell("length")
                _roots.operands[-1].append(value_205)
                value_206 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_204, value_205)
                _roots.operands[-1].append(value_206)
                value_207 = _Cell(value_206)
                _roots.operands[-1].append(value_207)
                value_208 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6(state, value_200, value_207)
                _roots.operands[-1].append(value_208)
                value_209 = _Cell(value_208)
                _roots.operands[-1].append(value_209)
                value_210 = local_t2p_l21253_e6a8768a07_13.get()
                _roots.operands[-1].append(value_210)
                value_211 = _Cell(value_210)
                _roots.operands[-1].append(value_211)
                value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_211)
                _roots.operands[-1].append(value_212)
                value_213 = _Cell(value_212)
                _roots.operands[-1].append(value_213)
                value_214 = _Cell("length")
                _roots.operands[-1].append(value_214)
                value_215 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_213, value_214)
                _roots.operands[-1].append(value_215)
                value_216 = _Cell(value_215)
                _roots.operands[-1].append(value_216)
                value_217 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6(state, value_209, value_216)
                _roots.operands[-1].append(value_217)
                value_218 = _Cell(value_217)
                _roots.operands[-1].append(value_218)
                value_219 = local_t2p_l21250_7eeaa0a6d0_4.get()
                _roots.operands[-1].append(value_219)
                value_220 = _storage._copy_37f69ecb266d05(value_219, False)
                _roots.operands[-1].append(value_220)
                value_221 = _Cell(value_220)
                _roots.operands[-1].append(value_221)
                value_222 = _Cell("diagnosticTruncated")
                _roots.operands[-1].append(value_222)
                value_223 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_221, value_222)
                _roots.operands[-1].append(value_223)
                value_224 = _Cell(value_223)
                _roots.operands[-1].append(value_224)
                value_225 = _Cell("length")
                _roots.operands[-1].append(value_225)
                value_226 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_224, value_225)
                _roots.operands[-1].append(value_226)
                value_227 = _Cell(value_226)
                _roots.operands[-1].append(value_227)
                value_228 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6(state, value_218, value_227)
                _roots.operands[-1].append(value_228)
                value_229 = _Cell(value_228)
                _roots.operands[-1].append(value_229)
                value_230 = 1.0
                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_230,))
                _roots.operands[-1].append(value_231)
                value_232 = _Cell(value_231)
                _roots.operands[-1].append(value_232)
                value_233 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6(state, value_229, value_232)
                _roots.operands[-1].append(value_233)
                value_234 = _Cell(value_233)
                _roots.operands[-1].append(value_234)
                value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_195, value_234)
            with _roots.heap.statement_context:
                value_236 = local_t2p_l21256_931b4727fa_25.get()
                _roots.operands[-1].append(value_236)
                value_237 = _Cell(value_236)
                _roots.operands[-1].append(value_237)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_238 = local_t2p_l21254_589f0c1b70_17.get()
                                _roots.operands[-1].append(value_238)
                                value_239 = _Cell(value_238)
                                _roots.operands[-1].append(value_239)
                                value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_239)
                                _roots.operands[-1].append(value_240)
                                local_t2p_l21270_31004545bb_240 = _roots.bind(_Cell(value_240))
                            with _roots.heap.statement_context:
                                value_242 = local_t2p_l21270_31004545bb_240.get()
                                _roots.operands[-1].append(value_242)
                                value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                                _roots.operands[-1].append(value_243)
                                value_244 = _Cell(value_243)
                                _roots.operands[-1].append(value_244)
                                value_245 = "slice"
                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_245,))
                                _roots.operands[-1].append(value_246)
                                value_247 = _Cell(value_246)
                                _roots.operands[-1].append(value_247)
                                value_248 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_244, value_247)
                                _roots.operands[-1].append(value_248)
                                local_t2p_l21271_8fc81a8f93_248 = _roots.bind(_Cell(value_248))
                            with _roots.heap.statement_context:
                                value_250 = local_t2p_l21270_31004545bb_240.get()
                                _roots.operands[-1].append(value_250)
                                value_251 = _storage._copy_37f69ecb266d05(value_250, False)
                                _roots.operands[-1].append(value_251)
                                value_252 = _Cell(value_251)
                                _roots.operands[-1].append(value_252)
                                value_253 = local_t2p_l21271_8fc81a8f93_248.get()
                                _roots.operands[-1].append(value_253)
                                value_254 = _storage._copy_37f69ecb266d05(value_253, False)
                                _roots.operands[-1].append(value_254)
                                value_255 = _Cell(value_254)
                                _roots.operands[-1].append(value_255)
                                value_256 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_252, value_255)
                                _roots.operands[-1].append(value_256)
                                local_t2p_l21272_ff8eda941a_256 = _roots.bind(_Cell(value_256))
                            value_258 = local_t2p_l21272_ff8eda941a_256.get()
                            _roots.operands[-1].append(value_258)
                            value_259 = _storage._copy_37f69ecb266d05(value_258, False)
                            _roots.operands[-1].append(value_259)
                            value_260 = _Cell(value_259)
                            _roots.operands[-1].append(value_260)
                            value_261 = local_t2p_l21270_31004545bb_240.get()
                            _roots.operands[-1].append(value_261)
                            value_262 = _storage._copy_37f69ecb266d05(value_261, False)
                            _roots.operands[-1].append(value_262)
                            value_263 = _Cell(value_262)
                            _roots.operands[-1].append(value_263)
                            value_264 = local_t2p_l21271_8fc81a8f93_248.get()
                            _roots.operands[-1].append(value_264)
                            value_265 = _storage._copy_37f69ecb266d05(value_264, False)
                            _roots.operands[-1].append(value_265)
                            value_266 = _Cell(value_265)
                            _roots.operands[-1].append(value_266)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_267 = local_t2p_l21255_7b4a16ac4f_21.get()
                                    _roots.operands[-1].append(value_267)
                                    value_268 = _Cell(value_267)
                                    _roots.operands[-1].append(value_268)
                                    value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_268)
                                    _roots.operands[-1].append(value_269)
                                    value_270 = _Cell(value_269)
                                    _roots.operands[-1].append(value_270)
                                    value_271 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_270)
                                    value_272 = _roots.keep(-(value_271))
                                    value_273 = value_272
                                    value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_273,))
                                    _roots.operands[-1].append(value_274)
                                    value_275 = _Cell(value_274)
                                    _roots.operands[-1].append(value_275)
                                    value_276 = _roots.keep(_Vector([value_275], 1))
                                    local_t2p_l21273_9b8290cbe8_276 = _roots.bind(_Cell(value_276))
                                value_278 = _roots.keep(local_t2p_l21273_9b8290cbe8_276)
                                value_279 = _roots.keep(value_278)
                            value_280 = _Cell(value_279)
                            _roots.operands[-1].append(value_280)
                            value_281 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_260, value_263, value_266, value_280)
                            _roots.operands[-1].append(value_281)
                            value_282 = _roots.keep(value_281)
                        local_t2p_l21274_88b317f3b2_282 = _roots.bind(_Cell(value_282))
                    with _roots.heap.statement_context:
                        value_284 = local_t2p_l21274_88b317f3b2_282.get()
                        _roots.operands[-1].append(value_284)
                        value_285 = _storage._copy_37f69ecb266d05(value_284, False)
                        _roots.operands[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _roots.operands[-1].append(value_286)
                        value_287 = "replace"
                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_287,))
                        _roots.operands[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _roots.operands[-1].append(value_289)
                        value_290 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_286, value_289)
                        _roots.operands[-1].append(value_290)
                        local_t2p_l21275_5633546bbe_290 = _roots.bind(_Cell(value_290))
                    with _roots.heap.statement_context:
                        value_292 = local_t2p_l21274_88b317f3b2_282.get()
                        _roots.operands[-1].append(value_292)
                        value_293 = _storage._copy_37f69ecb266d05(value_292, False)
                        _roots.operands[-1].append(value_293)
                        value_294 = _Cell(value_293)
                        _roots.operands[-1].append(value_294)
                        value_295 = local_t2p_l21275_5633546bbe_290.get()
                        _roots.operands[-1].append(value_295)
                        value_296 = _storage._copy_37f69ecb266d05(value_295, False)
                        _roots.operands[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _roots.operands[-1].append(value_297)
                        value_298 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_294, value_297)
                        _roots.operands[-1].append(value_298)
                        local_t2p_l21276_324e048739_298 = _roots.bind(_Cell(value_298))
                    value_300 = local_t2p_l21276_324e048739_298.get()
                    _roots.operands[-1].append(value_300)
                    value_301 = _storage._copy_37f69ecb266d05(value_300, False)
                    _roots.operands[-1].append(value_301)
                    value_302 = _Cell(value_301)
                    _roots.operands[-1].append(value_302)
                    value_303 = local_t2p_l21274_88b317f3b2_282.get()
                    _roots.operands[-1].append(value_303)
                    value_304 = _storage._copy_37f69ecb266d05(value_303, False)
                    _roots.operands[-1].append(value_304)
                    value_305 = _Cell(value_304)
                    _roots.operands[-1].append(value_305)
                    value_306 = local_t2p_l21275_5633546bbe_290.get()
                    _roots.operands[-1].append(value_306)
                    value_307 = _storage._copy_37f69ecb266d05(value_306, False)
                    _roots.operands[-1].append(value_307)
                    value_308 = _Cell(value_307)
                    _roots.operands[-1].append(value_308)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_309 = _Cell("/^[\\uDC00-\\uDFFF]/u")
                            _roots.operands[-1].append(value_309)
                            value_310 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_jsRegExpLiteral_35972___05d6ed0aeb(state, value_309)
                            _roots.operands[-1].append(value_310)
                            value_311 = _Cell(value_310)
                            _roots.operands[-1].append(value_311)
                            value_312 = ""
                            value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_312,))
                            _roots.operands[-1].append(value_313)
                            value_314 = _Cell(value_313)
                            _roots.operands[-1].append(value_314)
                            value_315 = _roots.keep(_Vector([value_311, value_314], 2))
                            local_t2p_l21277_a9b4759912_315 = _roots.bind(_Cell(value_315))
                        value_317 = _roots.keep(local_t2p_l21277_a9b4759912_315)
                        value_318 = _roots.keep(value_317)
                    value_319 = _Cell(value_318)
                    _roots.operands[-1].append(value_319)
                    value_320 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_302, value_305, value_308, value_319)
                    _roots.operands[-1].append(value_320)
                    value_321 = _roots.keep(value_320)
                value_322 = _Cell(value_321)
                _roots.operands[-1].append(value_322)
                value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_237, value_322)
            with _roots.heap.statement_context:
                value_324 = local_t2p_l21256_931b4727fa_25.get()
                _roots.operands[-1].append(value_324)
                value_325 = _Cell(value_324)
                _roots.operands[-1].append(value_325)
                value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_325)
                _roots.operands[-1].append(value_326)
                value_327 = _Cell(value_326)
                _roots.operands[-1].append(value_327)
                value_328 = local_t2p_l21249_d9a307691d_3.get()
                _roots.operands[-1].append(value_328)
                value_329 = _storage._copy_37f69ecb266d05(value_328, False)
                _roots.operands[-1].append(value_329)
                value_330 = _Cell(value_329)
                _roots.operands[-1].append(value_330)
                value_331 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_327, value_330)
                value_332 = value_331
                value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_332,))
                _roots.operands[-1].append(value_333)
                value_334 = _Cell(value_333)
                _roots.operands[-1].append(value_334)
                value_335 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_334)
                if value_335:
                    value_337 = local_t2p_l21249_d9a307691d_3.get()
                    _roots.operands[-1].append(value_337)
                    value_338 = _storage._copy_37f69ecb266d05(value_337, False)
                    _roots.operands[-1].append(value_338)
                    value_339 = _Cell(value_338)
                    _roots.operands[-1].append(value_339)
                    value_340 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_339)
                    value_336 = value_340
                else:
                    value_341 = local_t2p_l21250_7eeaa0a6d0_4.get()
                    _roots.operands[-1].append(value_341)
                    value_342 = _storage._copy_37f69ecb266d05(value_341, False)
                    _roots.operands[-1].append(value_342)
                    value_343 = _Cell(value_342)
                    _roots.operands[-1].append(value_343)
                    value_344 = _Cell("diagnosticTruncated")
                    _roots.operands[-1].append(value_344)
                    value_345 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_343, value_344)
                    _roots.operands[-1].append(value_345)
                    value_346 = _Cell(value_345)
                    _roots.operands[-1].append(value_346)
                    value_347 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_346)
                    value_348 = "" + value_347
                    value_349 = value_348 + "\n"
                    value_350 = local_t2p_l21256_931b4727fa_25.get()
                    _roots.operands[-1].append(value_350)
                    value_351 = _Cell(value_350)
                    _roots.operands[-1].append(value_351)
                    value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_351)
                    _roots.operands[-1].append(value_352)
                    value_353 = _Cell(value_352)
                    _roots.operands[-1].append(value_353)
                    value_354 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_353)
                    value_355 = value_349 + value_354
                    value_356 = value_355 + ""
                    value_336 = value_356
                value_357 = "" + value_336
                value_358 = value_357 + ""
                value_359 = local_t2p_l21253_e6a8768a07_13.get()
                _roots.operands[-1].append(value_359)
                value_360 = _Cell(value_359)
                _roots.operands[-1].append(value_360)
                value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_360)
                _roots.operands[-1].append(value_361)
                value_362 = _Cell(value_361)
                _roots.operands[-1].append(value_362)
                value_363 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_362)
                value_364 = value_358 + value_363
                value_365 = value_364 + ""
                value_366 = local_t2p_l21252_e999526c43_9.get()
                _roots.operands[-1].append(value_366)
                value_367 = _Cell(value_366)
                _roots.operands[-1].append(value_367)
                value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_367)
                _roots.operands[-1].append(value_368)
                value_369 = _Cell(value_368)
                _roots.operands[-1].append(value_369)
                value_370 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_369)
                value_371 = value_365 + value_370
                value_372 = value_371 + ""
                value_373 = value_372
                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_373,))
                _roots.operands[-1].append(value_374)
                _roots.operands[0].append(value_374)
                return value_374
            try:
                value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_375)
                return value_375
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a27ee9fbb = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_1a27ee9fbb(state, local_t2p_l21344_03d12abae1_0, local_t2p_l21345_a6c88b4a4e_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_1a27ee9fbb"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a27ee9fbb, unit_978244ecfe9e, unit_a28d0c353178, unit_f08feb880a07, unit_fd4515f40dc6
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a27ee9fbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_3 as unit_f08feb880a07
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_6 as unit_fd4515f40dc6
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a27ee9fbb = True
    with state._heap.frame(state, (local_t2p_l21344_03d12abae1_0, local_t2p_l21345_a6c88b4a4e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21345_a6c88b4a4e_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_6)
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l21345_a6c88b4a4e_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l21344_03d12abae1_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b, invoke, clone, state._function_code(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_15b68ee82b), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21345_a6c88b4a4e_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21344_03d12abae1_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8, invoke, clone, state._function_code(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_4722fca2f8), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05(state, local_t2p_l21356_ec083e77d2_0, local_t2p_l21357_53eff75312_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05, unit_a28d0c353178, unit_e39819493e77
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05 = True
    with state._heap.frame(state, (local_t2p_l21356_ec083e77d2_0, local_t2p_l21357_53eff75312_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21357_53eff75312_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21356_ec083e77d2_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_eb56a0643b), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792(state, local_t2p_l21380_3c82b7a1e5_0, local_t2p_l21381_4b45b50a1b_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792, unit_a28d0c353178, unit_b79ceab37471
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_f as unit_b79ceab37471
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5bf7b9e792 = True
    with state._heap.frame(state, (local_t2p_l21380_3c82b7a1e5_0, local_t2p_l21381_4b45b50a1b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21381_4b45b50a1b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("failure_5252")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("failure")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21381_4b45b50a1b_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21380_3c82b7a1e5_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170, invoke, clone, state._function_code(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_7fea64f170), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94(state, local_t2p_l21456_ed0e69b0d2_0, local_t2p_l21457_4af02c7ea0_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94, unit_232313f05355, unit_4ee3817c82d0, unit_a28d0c353178, unit_eb829ee37b31
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_a34c8d2b94 = True
    with state._heap.frame(state, (local_t2p_l21456_ed0e69b0d2_0, local_t2p_l21457_4af02c7ea0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21457_4af02c7ea0_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l21458_253f63126f_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21457_4af02c7ea0_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("@t2:async:4310:4322:excludedKeys")
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l21458_253f63126f_7.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_7329____da8f6ae3ee(state, value_10, value_11, value_14)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l21457_4af02c7ea0_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l21457_4af02c7ea0_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("@t2:async:4310:4322:objectPattern")
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l21458_253f63126f_7.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_17, value_27)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l21457_4af02c7ea0_1.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l21456_ed0e69b0d2_0.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                def value_33(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4(state, capture0, _Cell(argument1))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _Cell(value_34)
                        return value_33(value_35)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_2b0a730bf4), (state, capture0,))
                value_36 = _roots.keep(value_33(value_32))
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_30, value_37)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f(state, local_t2p_l21523_464a623370_0, local_t2p_l21524_5d483b2d1d_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f, unit_96dfa04f272c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e297f5119f = True
    with state._heap.frame(state, (local_t2p_l21523_464a623370_0, local_t2p_l21524_5d483b2d1d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21524_5d483b2d1d_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21524_5d483b2d1d_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21523_464a623370_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b(state, local_t2p_l21568_058f4c2f19_0, local_t2p_l21569_0ea5d65e2e_1, local_t2p_l21570_04e100b4cc_2):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b, unit_978244ecfe9e, unit_a28d0c353178, unit_b457f8ac08ad
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f6b908f86b = True
    with state._heap.frame(state, (local_t2p_l21568_058f4c2f19_0, local_t2p_l21569_0ea5d65e2e_1, local_t2p_l21570_04e100b4cc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l21569_0ea5d65e2e_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l21570_04e100b4cc_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l21571_b44f1509c3_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l21571_b44f1509c3_9.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell("@t2:async:3507:3521:parameterInput")
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l21570_04e100b4cc_2.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(0.0)
                            _roots.operands[-1].append(value_18)
                            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_14, value_15, value_20)
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l21571_b44f1509c3_9.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell("@t2:async:3523:3548:parameterInput")
                            _roots.operands[-1].append(value_24)
                            value_25 = local_t2p_l21570_04e100b4cc_2.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(1.0)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_26, value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_23, value_24, value_29)
                        with _roots.heap.statement_context:
                            value_31 = local_t2p_l21571_b44f1509c3_9.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("error_3507")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("error")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(True)
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_32, value_33, value_34, value_35)
                        with _roots.heap.statement_context:
                            value_37 = local_t2p_l21571_b44f1509c3_9.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("source_3523")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("source")
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(True)
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_38, value_39, value_40, value_41)
                        with _roots.heap.statement_context:
                            value_43 = local_t2p_l21571_b44f1509c3_9.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = local_t2p_l21568_058f4c2f19_0.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            def value_47(capture0):
                                def invoke(argument1):
                                    return unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864(state, capture0, _Cell(argument1))
                                def clone():
                                    value_48 = capture0.get()
                                    value_49 = _Cell(value_48)
                                    return value_47(value_49)
                                return _Function(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864, invoke, clone, state._function_code(unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864), (state, capture0,))
                            value_50 = _roots.keep(value_47(value_46))
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_44, value_51)
                            _roots.operands[-1].append(value_52)
                            raise _Return(value_52)
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21572_5dfe99143b_52 = _roots.bind(_Cell(value_12.value))
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l21571_b44f1509c3_9.get()
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = local_t2p_l21572_5dfe99143b_52.get()
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_55, value_58)
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l21571_b44f1509c3_9.get()
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_61)
                                    _roots.operands[-1].append(value_62)
                                    raise _Return(value_62)
                        else:
                            raise
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de(state, local_t2p_l21637_569272953b_0, local_t2p_l21638_cc9caceb25_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de, unit_7abfbabf4551, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a076ab6de = True
    with state._heap.frame(state, (local_t2p_l21637_569272953b_0, local_t2p_l21638_cc9caceb25_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("clearTimeout")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(True)
                _roots.operands[-1].append(value_4)
                value_5 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l21638_cc9caceb25_1.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("timer_6161")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_10, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_13], 1))
                        local_t2p_l21639_ef873fad1d_14 = _roots.bind(_Cell(value_14))
                    value_16 = _roots.keep(local_t2p_l21639_ef873fad1d_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("clearTimeout")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(True)
                _roots.operands[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_6, value_8, value_18, value_19, value_20)
                _roots.operands[-1].append(value_21)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l21638_cc9caceb25_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l21637_569272953b_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26(capture0):
                    def invoke(argument1):
                        return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711(state, capture0, _Cell(argument1))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _Cell(value_27)
                        return value_26(value_28)
                    return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711), (state, capture0,))
                value_29 = _roots.keep(value_26(value_25))
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_30)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_49a7a71db3 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_49a7a71db3(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_49a7a71db3"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_49a7a71db3, unit_b79ceab37471
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_49a7a71db3:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_f as unit_b79ceab37471
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_49a7a71db3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_69d65aa873(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
