# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_update_error_t_f9e5622f79 = False
def fn_t2p_main_apps_desktop_src_update_error_t_f9e5622f79(state, local_t2p_l21789_4b80b710eb_0, local_t2p_l21790_1f13380e78_1, local_t2p_l21791_283b261c18_2, local_t2p_l21792_a367bc81d4_3):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_f9e5622f79"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_f9e5622f79, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_f9e5622f79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_f9e5622f79 = True
    with state._heap.frame(state, (local_t2p_l21789_4b80b710eb_0, local_t2p_l21790_1f13380e78_1, local_t2p_l21791_283b261c18_2, local_t2p_l21792_a367bc81d4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("code")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l21793_d874fe1dc9_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = _Cell("kind")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(False)
                _roots.operands[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l21794_1f9867c7c9_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = _Cell("path")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(False)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l21795_f34748269b_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = _Cell("destination")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(False)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l21796_c8591c61cd_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l21792_a367bc81d4_3.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                _roots.operands[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell("Error")
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(True)
                                _roots.operands[-1].append(value_25)
                                value_26 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_24, value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, value_23, value_27)
                                value_29 = value_28
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_29,))
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_31)
                                value_33 = _roots.keep(not (value_32))
                                value_34 = value_33
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_34,))
                                _roots.operands[-1].append(value_35)
                                local_t2p_l21797_ddbf0ab78e_35 = _roots.bind(_Cell(value_35))
                            value_37 = local_t2p_l21797_ddbf0ab78e_35.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_39)
                            if value_40:
                                value_42 = local_t2p_l21797_ddbf0ab78e_35.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_41 = value_43
                            else:
                                value_44 = local_t2p_l21792_a367bc81d4_3.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = "code"
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_47,))
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_46, value_49)
                                value_51 = value_50
                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_51,))
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_53)
                                value_55 = _roots.keep(not (value_54))
                                value_56 = value_55
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_56,))
                                _roots.operands[-1].append(value_57)
                                value_41 = value_57
                            value_58 = _roots.keep(value_41)
                        local_t2p_l21798_0f1188ca80_58 = _roots.bind(_Cell(value_58))
                    value_60 = local_t2p_l21798_0f1188ca80_58.get()
                    _roots.operands[-1].append(value_60)
                    value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                    _roots.operands[-1].append(value_61)
                    value_62 = _Cell(value_61)
                    _roots.operands[-1].append(value_62)
                    value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_62)
                    if value_63:
                        value_65 = local_t2p_l21798_0f1188ca80_58.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                        _roots.operands[-1].append(value_66)
                        value_64 = value_66
                    else:
                        value_67 = local_t2p_l21792_a367bc81d4_3.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell("code")
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_69, value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_72)
                        value_74 = value_73
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_74,))
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = "string"
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_77,))
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_76, value_79)
                        value_81 = _roots.keep(not (value_80))
                        value_82 = value_81
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_82,))
                        _roots.operands[-1].append(value_83)
                        value_64 = value_83
                    value_84 = _roots.keep(value_64)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_85)
                if value_86:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_87)
                                local_t2p_l21799_fb898cfef6_87 = _roots.bind(_Cell(value_87))
                            value_89 = local_t2p_l21799_fb898cfef6_87.get()
                            _roots.operands[-1].append(value_89)
                            value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                            _roots.operands[-1].append(value_90)
                            value_91 = _roots.keep(value_90)
                        _roots.operands[0].append(value_91)
                        return value_91
                else:
                    pass
            with _roots.heap.statement_context:
                value_92 = local_t2p_l21793_d874fe1dc9_7.get()
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = local_t2p_l21792_a367bc81d4_3.get()
                _roots.operands[-1].append(value_94)
                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell("code")
                _roots.operands[-1].append(value_97)
                value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_96, value_97)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_93, value_99)
            with _roots.heap.statement_context:
                value_101 = local_t2p_l21794_1f9867c7c9_11.get()
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = local_t2p_l21793_d874fe1dc9_7.get()
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_104)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = "ENOSPC"
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_107,))
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(value_108)
                _roots.operands[-1].append(value_109)
                value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_106, value_109)
                value_111 = value_110
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_111,))
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_113)
                if value_114:
                    value_116 = "space"
                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_116,))
                    _roots.operands[-1].append(value_117)
                    value_115 = value_117
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_118 = "EACCES"
                                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_118,))
                                    value_120 = _Cell(value_119)
                                    value_121 = "EPERM"
                                    value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_121,))
                                    value_123 = _Cell(value_122)
                                    value_124 = "EROFS"
                                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_124,))
                                    value_126 = _Cell(value_125)
                                    value_127 = _Vector([value_120, value_123, value_126], 3)
                                    local_t2p_l21800_aed05f2ef9_127 = _roots.bind(_Cell(value_127))
                                finally:
                                    _roots.heap.poll()
                                value_129 = _roots.keep(local_t2p_l21800_aed05f2ef9_127)
                                value_130 = _roots.keep(value_129)
                            value_131 = _Cell(value_130)
                            _roots.operands[-1].append(value_131)
                            value_132 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_131)
                            _roots.operands[-1].append(value_132)
                            local_t2p_l21801_ab42aa5053_132 = _roots.bind(_Cell(value_132))
                        with _roots.heap.statement_context:
                            value_134 = local_t2p_l21801_ab42aa5053_132.get()
                            _roots.operands[-1].append(value_134)
                            value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                            _roots.operands[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _roots.operands[-1].append(value_136)
                            value_137 = "includes"
                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_137,))
                            _roots.operands[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _roots.operands[-1].append(value_139)
                            value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_136, value_139)
                            _roots.operands[-1].append(value_140)
                            local_t2p_l21802_5ba1906996_140 = _roots.bind(_Cell(value_140))
                        with _roots.heap.statement_context:
                            value_142 = local_t2p_l21801_ab42aa5053_132.get()
                            _roots.operands[-1].append(value_142)
                            value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                            _roots.operands[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _roots.operands[-1].append(value_144)
                            value_145 = local_t2p_l21802_5ba1906996_140.get()
                            _roots.operands[-1].append(value_145)
                            value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                            _roots.operands[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _roots.operands[-1].append(value_147)
                            value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_144, value_147)
                            _roots.operands[-1].append(value_148)
                            local_t2p_l21803_7c468023e1_148 = _roots.bind(_Cell(value_148))
                        value_150 = local_t2p_l21803_7c468023e1_148.get()
                        _roots.operands[-1].append(value_150)
                        value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                        _roots.operands[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _roots.operands[-1].append(value_152)
                        value_153 = local_t2p_l21801_ab42aa5053_132.get()
                        _roots.operands[-1].append(value_153)
                        value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                        _roots.operands[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        value_156 = local_t2p_l21802_5ba1906996_140.get()
                        _roots.operands[-1].append(value_156)
                        value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                        _roots.operands[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _roots.operands[-1].append(value_158)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_159 = local_t2p_l21793_d874fe1dc9_7.get()
                                _roots.operands[-1].append(value_159)
                                value_160 = _Cell(value_159)
                                _roots.operands[-1].append(value_160)
                                value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_160)
                                _roots.operands[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _roots.operands[-1].append(value_162)
                                value_163 = _roots.keep(_Vector([value_162], 1))
                                local_t2p_l21804_38089a28d4_163 = _roots.bind(_Cell(value_163))
                            value_165 = _roots.keep(local_t2p_l21804_38089a28d4_163)
                            value_166 = _roots.keep(value_165)
                        value_167 = _Cell(value_166)
                        _roots.operands[-1].append(value_167)
                        value_168 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_152, value_155, value_158, value_167)
                        _roots.operands[-1].append(value_168)
                        value_169 = _roots.keep(value_168)
                    value_170 = _Cell(value_169)
                    _roots.operands[-1].append(value_170)
                    value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_170)
                    if value_171:
                        value_173 = "permission"
                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_173,))
                        _roots.operands[-1].append(value_174)
                        value_172 = value_174
                    else:
                        value_175 = local_t2p_l21793_d874fe1dc9_7.get()
                        _roots.operands[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _roots.operands[-1].append(value_176)
                        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_176)
                        _roots.operands[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _roots.operands[-1].append(value_178)
                        value_179 = "EBUSY"
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_179,))
                        _roots.operands[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _roots.operands[-1].append(value_181)
                        value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_178, value_181)
                        value_183 = value_182
                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_183,))
                        _roots.operands[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_185)
                        if value_186:
                            value_188 = "busy"
                            value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_188,))
                            _roots.operands[-1].append(value_189)
                            value_187 = value_189
                        else:
                            value_190 = _Cell("undefined")
                            _roots.operands[-1].append(value_190)
                            value_191 = _Cell(True)
                            _roots.operands[-1].append(value_191)
                            value_192 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_190, value_191)
                            _roots.operands[-1].append(value_192)
                            value_187 = value_192
                        value_172 = value_187
                    value_115 = value_172
                value_193 = _Cell(value_115)
                _roots.operands[-1].append(value_193)
                value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_102, value_193)
            with _roots.heap.statement_context:
                value_195 = local_t2p_l21795_f34748269b_15.get()
                _roots.operands[-1].append(value_195)
                value_196 = _Cell(value_195)
                _roots.operands[-1].append(value_196)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_197 = local_t2p_l21792_a367bc81d4_3.get()
                        _roots.operands[-1].append(value_197)
                        value_198 = _storage._copy_37f69ecb266d05(value_197, False)
                        _roots.operands[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _roots.operands[-1].append(value_199)
                        value_200 = "path"
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_200,))
                        _roots.operands[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _roots.operands[-1].append(value_202)
                        value_203 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_199, value_202)
                        value_204 = value_203
                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_204,))
                        _roots.operands[-1].append(value_205)
                        local_t2p_l21805_0f9d31394b_205 = _roots.bind(_Cell(value_205))
                    value_207 = local_t2p_l21805_0f9d31394b_205.get()
                    _roots.operands[-1].append(value_207)
                    value_208 = _storage._copy_37f69ecb266d05(value_207, False)
                    _roots.operands[-1].append(value_208)
                    value_209 = _Cell(value_208)
                    _roots.operands[-1].append(value_209)
                    value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_209)
                    if value_210:
                        value_212 = local_t2p_l21792_a367bc81d4_3.get()
                        _roots.operands[-1].append(value_212)
                        value_213 = _storage._copy_37f69ecb266d05(value_212, False)
                        _roots.operands[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _roots.operands[-1].append(value_214)
                        value_215 = _Cell("path")
                        _roots.operands[-1].append(value_215)
                        value_216 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_214, value_215)
                        _roots.operands[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _roots.operands[-1].append(value_217)
                        value_218 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_217)
                        value_219 = value_218
                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_219,))
                        _roots.operands[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _roots.operands[-1].append(value_221)
                        value_222 = "string"
                        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_222,))
                        _roots.operands[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _roots.operands[-1].append(value_224)
                        value_225 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_221, value_224)
                        value_226 = value_225
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_226,))
                        _roots.operands[-1].append(value_227)
                        value_211 = value_227
                    else:
                        value_228 = local_t2p_l21805_0f9d31394b_205.get()
                        _roots.operands[-1].append(value_228)
                        value_229 = _storage._copy_37f69ecb266d05(value_228, False)
                        _roots.operands[-1].append(value_229)
                        value_211 = value_229
                    value_230 = _roots.keep(value_211)
                value_231 = _Cell(value_230)
                _roots.operands[-1].append(value_231)
                value_232 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_231)
                if value_232:
                    value_234 = local_t2p_l21792_a367bc81d4_3.get()
                    _roots.operands[-1].append(value_234)
                    value_235 = _storage._copy_37f69ecb266d05(value_234, False)
                    _roots.operands[-1].append(value_235)
                    value_236 = _Cell(value_235)
                    _roots.operands[-1].append(value_236)
                    value_237 = _Cell("path")
                    _roots.operands[-1].append(value_237)
                    value_238 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_236, value_237)
                    _roots.operands[-1].append(value_238)
                    value_233 = value_238
                else:
                    value_239 = _Cell("undefined")
                    _roots.operands[-1].append(value_239)
                    value_240 = _Cell(True)
                    _roots.operands[-1].append(value_240)
                    value_241 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_239, value_240)
                    _roots.operands[-1].append(value_241)
                    value_233 = value_241
                value_242 = _Cell(value_233)
                _roots.operands[-1].append(value_242)
                value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_196, value_242)
            with _roots.heap.statement_context:
                value_244 = local_t2p_l21796_c8591c61cd_19.get()
                _roots.operands[-1].append(value_244)
                value_245 = _Cell(value_244)
                _roots.operands[-1].append(value_245)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_246 = local_t2p_l21792_a367bc81d4_3.get()
                        _roots.operands[-1].append(value_246)
                        value_247 = _storage._copy_37f69ecb266d05(value_246, False)
                        _roots.operands[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _roots.operands[-1].append(value_248)
                        value_249 = "dest"
                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_249,))
                        _roots.operands[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _roots.operands[-1].append(value_251)
                        value_252 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_248, value_251)
                        value_253 = value_252
                        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_253,))
                        _roots.operands[-1].append(value_254)
                        local_t2p_l21806_c9fc47b565_254 = _roots.bind(_Cell(value_254))
                    value_256 = local_t2p_l21806_c9fc47b565_254.get()
                    _roots.operands[-1].append(value_256)
                    value_257 = _storage._copy_37f69ecb266d05(value_256, False)
                    _roots.operands[-1].append(value_257)
                    value_258 = _Cell(value_257)
                    _roots.operands[-1].append(value_258)
                    value_259 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_258)
                    if value_259:
                        value_261 = local_t2p_l21792_a367bc81d4_3.get()
                        _roots.operands[-1].append(value_261)
                        value_262 = _storage._copy_37f69ecb266d05(value_261, False)
                        _roots.operands[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _roots.operands[-1].append(value_263)
                        value_264 = _Cell("dest")
                        _roots.operands[-1].append(value_264)
                        value_265 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_263, value_264)
                        _roots.operands[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _roots.operands[-1].append(value_266)
                        value_267 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_266)
                        value_268 = value_267
                        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_268,))
                        _roots.operands[-1].append(value_269)
                        value_270 = _Cell(value_269)
                        _roots.operands[-1].append(value_270)
                        value_271 = "string"
                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_271,))
                        _roots.operands[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _roots.operands[-1].append(value_273)
                        value_274 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_270, value_273)
                        value_275 = value_274
                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_275,))
                        _roots.operands[-1].append(value_276)
                        value_260 = value_276
                    else:
                        value_277 = local_t2p_l21806_c9fc47b565_254.get()
                        _roots.operands[-1].append(value_277)
                        value_278 = _storage._copy_37f69ecb266d05(value_277, False)
                        _roots.operands[-1].append(value_278)
                        value_260 = value_278
                    value_279 = _roots.keep(value_260)
                value_280 = _Cell(value_279)
                _roots.operands[-1].append(value_280)
                value_281 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_280)
                if value_281:
                    value_283 = local_t2p_l21792_a367bc81d4_3.get()
                    _roots.operands[-1].append(value_283)
                    value_284 = _storage._copy_37f69ecb266d05(value_283, False)
                    _roots.operands[-1].append(value_284)
                    value_285 = _Cell(value_284)
                    _roots.operands[-1].append(value_285)
                    value_286 = _Cell("dest")
                    _roots.operands[-1].append(value_286)
                    value_287 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_285, value_286)
                    _roots.operands[-1].append(value_287)
                    value_282 = value_287
                else:
                    value_288 = _Cell("undefined")
                    _roots.operands[-1].append(value_288)
                    value_289 = _Cell(True)
                    _roots.operands[-1].append(value_289)
                    value_290 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_288, value_289)
                    _roots.operands[-1].append(value_290)
                    value_282 = value_290
                value_291 = _Cell(value_282)
                _roots.operands[-1].append(value_291)
                value_292 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_245, value_291)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_293 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_293)
                        local_t2p_l21807_ab43b1d5e4_293 = _roots.bind(_Cell(value_293))
                    with _roots.heap.statement_context:
                        value_295 = local_t2p_l21807_ab43b1d5e4_293.get()
                        _roots.operands[-1].append(value_295)
                        value_296 = _storage._copy_37f69ecb266d05(value_295, False)
                        _roots.operands[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _roots.operands[-1].append(value_297)
                        value_298 = local_t2p_l21794_1f9867c7c9_11.get()
                        _roots.operands[-1].append(value_298)
                        value_299 = _Cell(value_298)
                        _roots.operands[-1].append(value_299)
                        value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_299)
                        _roots.operands[-1].append(value_300)
                        value_301 = _Cell(value_300)
                        _roots.operands[-1].append(value_301)
                        value_302 = _Cell("undefined")
                        _roots.operands[-1].append(value_302)
                        value_303 = _Cell(True)
                        _roots.operands[-1].append(value_303)
                        value_304 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_302, value_303)
                        _roots.operands[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _roots.operands[-1].append(value_305)
                        value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_301, value_305)
                        value_307 = value_306
                        value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_307,))
                        _roots.operands[-1].append(value_308)
                        value_309 = _Cell(value_308)
                        _roots.operands[-1].append(value_309)
                        value_310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_309)
                        if value_310:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_312 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_312)
                                    local_t2p_l21808_40d20d9e83_312 = _roots.bind(_Cell(value_312))
                                value_314 = local_t2p_l21808_40d20d9e83_312.get()
                                _roots.operands[-1].append(value_314)
                                value_315 = _storage._copy_37f69ecb266d05(value_314, False)
                                _roots.operands[-1].append(value_315)
                                value_316 = _roots.keep(value_315)
                            value_311 = value_316
                        else:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_317 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_317)
                                    local_t2p_l21809_23dd43753a_317 = _roots.bind(_Cell(value_317))
                                with _roots.heap.statement_context:
                                    value_319 = local_t2p_l21809_23dd43753a_317.get()
                                    _roots.operands[-1].append(value_319)
                                    value_320 = _storage._copy_37f69ecb266d05(value_319, False)
                                    _roots.operands[-1].append(value_320)
                                    value_321 = _Cell(value_320)
                                    _roots.operands[-1].append(value_321)
                                    value_322 = _Cell("downloadFailure")
                                    _roots.operands[-1].append(value_322)
                                    value_323 = local_t2p_l21794_1f9867c7c9_11.get()
                                    _roots.operands[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _roots.operands[-1].append(value_324)
                                    value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_324)
                                    _roots.operands[-1].append(value_325)
                                    value_326 = _Cell(value_325)
                                    _roots.operands[-1].append(value_326)
                                    value_327 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_321, value_322, value_326)
                                value_328 = local_t2p_l21809_23dd43753a_317.get()
                                _roots.operands[-1].append(value_328)
                                value_329 = _storage._copy_37f69ecb266d05(value_328, False)
                                _roots.operands[-1].append(value_329)
                                value_330 = _roots.keep(value_329)
                            value_311 = value_330
                        value_331 = _Cell(value_311)
                        _roots.operands[-1].append(value_331)
                        value_332 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_297, value_331)
                    with _roots.heap.statement_context:
                        value_333 = local_t2p_l21807_ab43b1d5e4_293.get()
                        _roots.operands[-1].append(value_333)
                        value_334 = _storage._copy_37f69ecb266d05(value_333, False)
                        _roots.operands[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _roots.operands[-1].append(value_335)
                        value_336 = _Cell("technicalDetails")
                        _roots.operands[-1].append(value_336)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_337():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_338 = local_t2p_l21793_d874fe1dc9_7.get()
                                                    _roots.operands[-1].append(value_338)
                                                    value_339 = _Cell(value_338)
                                                    _roots.operands[-1].append(value_339)
                                                    value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_339)
                                                    _roots.operands[-1].append(value_340)
                                                    value_341 = _Cell(value_340)
                                                    _roots.operands[-1].append(value_341)
                                                    value_342 = local_t2p_l21792_a367bc81d4_3.get()
                                                    _roots.operands[-1].append(value_342)
                                                    value_343 = _storage._copy_37f69ecb266d05(value_342, False)
                                                    _roots.operands[-1].append(value_343)
                                                    value_344 = _Cell(value_343)
                                                    _roots.operands[-1].append(value_344)
                                                    value_345 = _Cell("message")
                                                    _roots.operands[-1].append(value_345)
                                                    value_346 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_344, value_345)
                                                    _roots.operands[-1].append(value_346)
                                                    value_347 = _Cell(value_346)
                                                    _roots.operands[-1].append(value_347)
                                                    value_348 = local_t2p_l21795_f34748269b_15.get()
                                                    _roots.operands[-1].append(value_348)
                                                    value_349 = _Cell(value_348)
                                                    _roots.operands[-1].append(value_349)
                                                    value_350 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_349)
                                                    _roots.operands[-1].append(value_350)
                                                    value_351 = _Cell(value_350)
                                                    _roots.operands[-1].append(value_351)
                                                    value_352 = local_t2p_l21796_c8591c61cd_19.get()
                                                    _roots.operands[-1].append(value_352)
                                                    value_353 = _Cell(value_352)
                                                    _roots.operands[-1].append(value_353)
                                                    value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_353)
                                                    _roots.operands[-1].append(value_354)
                                                    value_355 = _Cell(value_354)
                                                    _roots.operands[-1].append(value_355)
                                                    value_356 = _roots.keep(_Vector([value_341, value_347, value_351, value_355], 4))
                                                    local_t2p_l21810_7ff1808f5c_356 = _roots.bind(_Cell(value_356))
                                                value_358 = _roots.keep(local_t2p_l21810_7ff1808f5c_356)
                                                value_359 = _roots.keep(value_358)
                                            return value_359
                                        value_360 = _roots.keep(value_337())
                                        value_361 = _Cell(value_360)
                                        _roots.operands[-1].append(value_361)
                                        value_362 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_361)
                                        _roots.operands[-1].append(value_362)
                                        local_t2p_l21811_24ca740faf_362 = _roots.bind(_Cell(value_362))
                                    with _roots.heap.statement_context:
                                        value_364 = local_t2p_l21811_24ca740faf_362.get()
                                        _roots.operands[-1].append(value_364)
                                        value_365 = _storage._copy_37f69ecb266d05(value_364, False)
                                        _roots.operands[-1].append(value_365)
                                        value_366 = _Cell(value_365)
                                        _roots.operands[-1].append(value_366)
                                        value_367 = "filter"
                                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_367,))
                                        _roots.operands[-1].append(value_368)
                                        value_369 = _Cell(value_368)
                                        _roots.operands[-1].append(value_369)
                                        value_370 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_366, value_369)
                                        _roots.operands[-1].append(value_370)
                                        local_t2p_l21812_b89301e5cd_370 = _roots.bind(_Cell(value_370))
                                    with _roots.heap.statement_context:
                                        value_372 = local_t2p_l21811_24ca740faf_362.get()
                                        _roots.operands[-1].append(value_372)
                                        value_373 = _storage._copy_37f69ecb266d05(value_372, False)
                                        _roots.operands[-1].append(value_373)
                                        value_374 = _Cell(value_373)
                                        _roots.operands[-1].append(value_374)
                                        value_375 = local_t2p_l21812_b89301e5cd_370.get()
                                        _roots.operands[-1].append(value_375)
                                        value_376 = _storage._copy_37f69ecb266d05(value_375, False)
                                        _roots.operands[-1].append(value_376)
                                        value_377 = _Cell(value_376)
                                        _roots.operands[-1].append(value_377)
                                        value_378 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_374, value_377)
                                        _roots.operands[-1].append(value_378)
                                        local_t2p_l21813_0c7c7edf17_378 = _roots.bind(_Cell(value_378))
                                    value_380 = local_t2p_l21813_0c7c7edf17_378.get()
                                    _roots.operands[-1].append(value_380)
                                    value_381 = _storage._copy_37f69ecb266d05(value_380, False)
                                    _roots.operands[-1].append(value_381)
                                    value_382 = _Cell(value_381)
                                    _roots.operands[-1].append(value_382)
                                    value_383 = local_t2p_l21811_24ca740faf_362.get()
                                    _roots.operands[-1].append(value_383)
                                    value_384 = _storage._copy_37f69ecb266d05(value_383, False)
                                    _roots.operands[-1].append(value_384)
                                    value_385 = _Cell(value_384)
                                    _roots.operands[-1].append(value_385)
                                    value_386 = local_t2p_l21812_b89301e5cd_370.get()
                                    _roots.operands[-1].append(value_386)
                                    value_387 = _storage._copy_37f69ecb266d05(value_386, False)
                                    _roots.operands[-1].append(value_387)
                                    value_388 = _Cell(value_387)
                                    _roots.operands[-1].append(value_388)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_389 = _Cell("")
                                            _roots.operands[-1].append(value_389)
                                            value_390 = _Cell(1.0)
                                            _roots.operands[-1].append(value_390)
                                            value_391 = _Cell("")
                                            _roots.operands[-1].append(value_391)
                                            value_392 = _Cell(False)
                                            _roots.operands[-1].append(value_392)
                                            value_393 = _Cell(True)
                                            _roots.operands[-1].append(value_393)
                                            def value_394():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_394()
                                                return _Function(fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e), (state, ))
                                            value_395 = _roots.keep(value_394())
                                            value_396 = _Cell(value_395)
                                            _roots.operands[-1].append(value_396)
                                            value_397 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_389, value_390, value_391, value_392, value_393, value_396)
                                            _roots.operands[-1].append(value_397)
                                            value_398 = _Cell(value_397)
                                            _roots.operands[-1].append(value_398)
                                            value_399 = _roots.keep(_Vector([value_398], 1))
                                            local_t2p_l21814_75e89690d2_399 = _roots.bind(_Cell(value_399))
                                        value_401 = _roots.keep(local_t2p_l21814_75e89690d2_399)
                                        value_402 = _roots.keep(value_401)
                                    value_403 = _Cell(value_402)
                                    _roots.operands[-1].append(value_403)
                                    value_404 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_382, value_385, value_388, value_403)
                                    _roots.operands[-1].append(value_404)
                                    value_405 = _roots.keep(value_404)
                                local_t2p_l21815_b76e06b367_405 = _roots.bind(_Cell(value_405))
                            with _roots.heap.statement_context:
                                value_407 = local_t2p_l21815_b76e06b367_405.get()
                                _roots.operands[-1].append(value_407)
                                value_408 = _storage._copy_37f69ecb266d05(value_407, False)
                                _roots.operands[-1].append(value_408)
                                value_409 = _Cell(value_408)
                                _roots.operands[-1].append(value_409)
                                value_410 = "join"
                                value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_410,))
                                _roots.operands[-1].append(value_411)
                                value_412 = _Cell(value_411)
                                _roots.operands[-1].append(value_412)
                                value_413 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_409, value_412)
                                _roots.operands[-1].append(value_413)
                                local_t2p_l21816_e5727b1a91_413 = _roots.bind(_Cell(value_413))
                            with _roots.heap.statement_context:
                                value_415 = local_t2p_l21815_b76e06b367_405.get()
                                _roots.operands[-1].append(value_415)
                                value_416 = _storage._copy_37f69ecb266d05(value_415, False)
                                _roots.operands[-1].append(value_416)
                                value_417 = _Cell(value_416)
                                _roots.operands[-1].append(value_417)
                                value_418 = local_t2p_l21816_e5727b1a91_413.get()
                                _roots.operands[-1].append(value_418)
                                value_419 = _storage._copy_37f69ecb266d05(value_418, False)
                                _roots.operands[-1].append(value_419)
                                value_420 = _Cell(value_419)
                                _roots.operands[-1].append(value_420)
                                value_421 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_417, value_420)
                                _roots.operands[-1].append(value_421)
                                local_t2p_l21817_de0124cee4_421 = _roots.bind(_Cell(value_421))
                            value_423 = local_t2p_l21817_de0124cee4_421.get()
                            _roots.operands[-1].append(value_423)
                            value_424 = _storage._copy_37f69ecb266d05(value_423, False)
                            _roots.operands[-1].append(value_424)
                            value_425 = _Cell(value_424)
                            _roots.operands[-1].append(value_425)
                            value_426 = local_t2p_l21815_b76e06b367_405.get()
                            _roots.operands[-1].append(value_426)
                            value_427 = _storage._copy_37f69ecb266d05(value_426, False)
                            _roots.operands[-1].append(value_427)
                            value_428 = _Cell(value_427)
                            _roots.operands[-1].append(value_428)
                            value_429 = local_t2p_l21816_e5727b1a91_413.get()
                            _roots.operands[-1].append(value_429)
                            value_430 = _storage._copy_37f69ecb266d05(value_429, False)
                            _roots.operands[-1].append(value_430)
                            value_431 = _Cell(value_430)
                            _roots.operands[-1].append(value_431)
                            with _roots.heap.scope_context:
                                try:
                                    value_432 = "\n"
                                    value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_432,))
                                    value_434 = _Cell(value_433)
                                    value_435 = _Vector([value_434], 1)
                                    local_t2p_l21818_056f701653_435 = _roots.bind(_Cell(value_435))
                                finally:
                                    _roots.heap.poll()
                                value_437 = _roots.keep(local_t2p_l21818_056f701653_435)
                                value_438 = _roots.keep(value_437)
                            value_439 = _Cell(value_438)
                            _roots.operands[-1].append(value_439)
                            value_440 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_425, value_428, value_431, value_439)
                            _roots.operands[-1].append(value_440)
                            value_441 = _roots.keep(value_440)
                        value_442 = _Cell(value_441)
                        _roots.operands[-1].append(value_442)
                        value_443 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_335, value_336, value_442)
                    value_444 = local_t2p_l21807_ab43b1d5e4_293.get()
                    _roots.operands[-1].append(value_444)
                    value_445 = _storage._copy_37f69ecb266d05(value_444, False)
                    _roots.operands[-1].append(value_445)
                    value_446 = _roots.keep(value_445)
                _roots.operands[0].append(value_446)
                return value_446
            try:
                value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_447)
                return value_447
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292 = False
def fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_be1e21d1ef0d, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_update_error_t_e18f0cbcda.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("DesktopUpdatePreparationError")
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(False)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l21819_154d94319b_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = _Cell("Error")
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(True)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_7, value_8)
                        _roots.operands[-1].append(value_9)
                        local_t2p_l21820_e4f4ba1029_9 = _roots.bind(_Cell(value_9))
                    with _roots.heap.statement_context:
                        value_11 = _Cell("DesktopUpdatePreparationError")
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l21819_154d94319b_5.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l21820_e4f4ba1029_9.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        def value_17(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_18 = capture0.get()
                                value_19 = _Cell(value_18)
                                value_20 = capture1.get()
                                value_21 = _storage._copy_37f69ecb266d05(value_20, True)
                                value_22 = _Cell(value_21)
                                return value_17(value_19, value_22)
                            return _Function(fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a), (state, capture0, capture1,))
                        value_23 = _roots.keep(value_17(value_13, value_16))
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l21820_e4f4ba1029_9.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDerivedClassNew_69368___701123f416(state, value_11, value_24, value_27)
                        _roots.operands[-1].append(value_28)
                        local_t2p_l21821_5a43f545cb_28 = _roots.bind(_Cell(value_28))
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l21821_5a43f545cb_28.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell("prototype")
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_32, value_33)
                        _roots.operands[-1].append(value_34)
                        local_t2p_l21822_775dd5d1ed_34 = _roots.bind(_Cell(value_34))
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l21819_154d94319b_5.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = local_t2p_l21821_5a43f545cb_28.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_37, value_40)
                    value_42 = local_t2p_l21821_5a43f545cb_28.get()
                    _roots.operands[-1].append(value_42)
                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                    _roots.operands[-1].append(value_43)
                    value_44 = _roots.keep(value_43)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_45)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_error_t_ca682ef3a8(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_ca682ef3a8"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l21823_f97ed6ae0f_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l21823_f97ed6ae0f_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_8bcc313d00 = False
def fn_t2p_main_apps_desktop_src_update_error_t_8bcc313d00(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_8bcc313d00"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_8bcc313d00, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_8bcc313d00:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_8bcc313d00 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_6588121517 = False
def fn_t2p_main_apps_desktop_src_update_error_t_6588121517(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_6588121517"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_6588121517, unit_5f1acd6a945c
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_6588121517:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_6588121517 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("DesktopUpdatePreparationError")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("DesktopUpdatePreparationError_270")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_error_t_ccf098add2(state)
                    def clone():
                        return value_5()
                    return _Function(fn_t2p_main_apps_desktop_src_update_error_t_ccf098add2, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_ccf098add2), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_6a3577135a(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("downloadFailureDetails")
                _roots.operands[-1].append(value_10)
                value_11 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("downloadFailureDetails_967")
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223(state)
                    def clone():
                        return value_14()
                    return _Function(fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_10, value_12, value_13, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l21824_da8c1c8586_19 = _roots.bind(_Cell(value_19))
            try:
                value_21 = local_t2p_l21824_da8c1c8586_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_error_t_e30c0421f9(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_e30c0421f9"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l21825_fd0867ae6f_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l21825_fd0867ae6f_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_333d950250 = False
def fn_t2p_main_apps_desktop_src_update_error_t_333d950250(state, local_t2p_l21826_e04f27bd83_0, local_t2p_l21827_ca8763d207_1, local_t2p_l21828_6f7d29da84_2, local_t2p_l21829_fb189f49cf_3, local_t2p_l21830_794e02208c_4, local_t2p_l21831_56e39ac2cf_5) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_333d950250"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_333d950250, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_333d950250:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_333d950250 = True
    with state._heap.frame(state, (local_t2p_l21826_e04f27bd83_0, local_t2p_l21827_ca8763d207_1, local_t2p_l21828_6f7d29da84_2, local_t2p_l21829_fb189f49cf_3, local_t2p_l21830_794e02208c_4, local_t2p_l21831_56e39ac2cf_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21828_6f7d29da84_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21827_ca8763d207_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l21830_794e02208c_4.get()
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        value_15 = _Cell(value_14)
                        value_16 = _Vector([value_15], 1)
                        local_t2p_l21832_2491318328_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    value_18 = _roots.keep(local_t2p_l21832_2491318328_16)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstruct_78449____c8cbe0f573(state, value_9, value_12, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l21827_ca8763d207_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("kind")
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l21829_fb189f49cf_3.get()
                _roots.operands[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_24, value_25, value_28)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l21827_ca8763d207_1.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("technicalDetails")
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l21831_56e39ac2cf_5.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_32, value_33, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a = False
def fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a(state, local_t2p_l21833_809923ec4d_0, local_t2p_l21834_e36fa19688_1, local_t2p_l21835_8fc60b53d0_2, local_t2p_l21836_a15f950509_3):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_9249eb5e4a = True
    with state._heap.frame(state, (local_t2p_l21833_809923ec4d_0, local_t2p_l21834_e36fa19688_1, local_t2p_l21835_8fc60b53d0_2, local_t2p_l21836_a15f950509_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21833_809923ec4d_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l21835_8fc60b53d0_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21834_e36fa19688_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21836_a15f950509_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l21836_a15f950509_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(1.0)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l21836_a15f950509_3.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(2.0)
                _roots.operands[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_24, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = fn_t2p_main_apps_desktop_src_update_error_t_333d950250(state, value_6, value_9, value_12, value_17, value_22, value_27)
            try:
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_b6861795a1 = False
def fn_t2p_main_apps_desktop_src_update_error_t_b6861795a1(state, local_t2p_l21837_7cbc3a1bfb_0, local_t2p_l21838_0cf9bdf9cd_1, local_t2p_l21839_667a2e6ae3_2, local_t2p_l21840_70db0c920d_3):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_b6861795a1"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_b6861795a1, unit_7b3fe7ddb961, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_b6861795a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_b6861795a1 = True
    with state._heap.frame(state, (local_t2p_l21837_7cbc3a1bfb_0, local_t2p_l21838_0cf9bdf9cd_1, local_t2p_l21839_667a2e6ae3_2, local_t2p_l21840_70db0c920d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21840_70db0c920d_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("undefined")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_7, value_11)
                value_13 = _roots.keep(not (value_12))
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_14,))
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e = False
def fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e(state, local_t2p_l21841_9cf165aac6_0, local_t2p_l21842_f855a9f497_1, local_t2p_l21843_af28398906_2, local_t2p_l21844_83b160ca43_3):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_693bd3362e = True
    with state._heap.frame(state, (local_t2p_l21841_9cf165aac6_0, local_t2p_l21842_f855a9f497_1, local_t2p_l21843_af28398906_2, local_t2p_l21844_83b160ca43_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21844_83b160ca43_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l21841_9cf165aac6_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21842_f855a9f497_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21844_83b160ca43_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_main_apps_desktop_src_update_error_t_b6861795a1(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_error_t_fd174851da(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_fd174851da"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_main_apps_desktop_src_update_error_t_ccf098add2(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_ccf098add2"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_update_error_t_e18f0cbcda.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5 = False
def fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5(state, local_t2p_l21845_0533e078e8_0, local_t2p_l21846_2440d744b9_1, local_t2p_l21847_e602cad672_2, local_t2p_l21848_2a6498bf9f_3):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5 = True
    with state._heap.frame(state, (local_t2p_l21845_0533e078e8_0, local_t2p_l21846_2440d744b9_1, local_t2p_l21847_e602cad672_2, local_t2p_l21848_2a6498bf9f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21846_2440d744b9_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21848_2a6498bf9f_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21845_0533e078e8_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21848_2a6498bf9f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_main_apps_desktop_src_update_error_t_f9e5622f79(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223 = False
def fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223, unit_232313f05355
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_ac447b7223 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_update_error_ts:967")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("downloadFailureDetails")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_7b662bd7b5), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_ab099ad8fd = False
def fn_t2p_main_apps_desktop_src_update_error_t_ab099ad8fd(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_ab099ad8fd"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_ab099ad8fd, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_ab099ad8fd:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_ab099ad8fd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_error_t_ca682ef3a8(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_main_apps_desktop_src_update_error_t_ca682ef3a8, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_ca682ef3a8), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292(state)
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_7f99e8f292), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_error_t_6588121517(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_update_error_t_6588121517, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_6588121517), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_update_error_t_e30c0421f9(state)
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_main_apps_desktop_src_update_error_t_e30c0421f9, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_update_error_t_e30c0421f9), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_c426141f53 = False
def fn_t2p_main_apps_desktop_src_update_error_t_c426141f53(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_c426141f53"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_c426141f53, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_c426141f53:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_c426141f53 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("DesktopUpdatePreparationError")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(True)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_update_error_t_6e613aa5de = False
def fn_t2p_main_apps_desktop_src_update_error_t_6e613aa5de(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_6e613aa5de"
    global _linked_fn_t2p_main_apps_desktop_src_update_error_t_6e613aa5de, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_update_error_t_6e613aa5de:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_update_error_t_6e613aa5de = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46337_d17dd76752_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46337_d17dd76752_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_error_t_eb84edebcf(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_eb84edebcf"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_update_error_t_ab099ad8fd(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_error_t_4a34a61d72(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_4a34a61d72"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_update_error_t_c426141f53(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_error_t_9f9c10a272(state):
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_9f9c10a272"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_update_error_t_6e613aa5de(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_update_error_t_59ee22b143(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_update_error_t_59ee22b143"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_update_error_t_eb84edebcf(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
