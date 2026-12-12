# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_159748f518 = False
def fn_t2p_main_apps_desktop_src_welcome_window_159748f518(state, local_t2p_l20497_62d345166d_0, local_t2p_l20498_c4d31713f7_1, local_t2p_l20499_d5659b77f1_2, local_t2p_l20500_3d3f0e83ef_3, local_t2p_l20501_9ce4412e18_4):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_159748f518"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_159748f518, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_ca9fd11e9478, unit_d79bc5f7d0bd, unit_de618a50001c, unit_edcfcb5b6843, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_159748f518:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_159748f518 = True
    with state._heap.frame(state, (local_t2p_l20497_62d345166d_0, local_t2p_l20498_c4d31713f7_1, local_t2p_l20499_d5659b77f1_2, local_t2p_l20500_3d3f0e83ef_3, local_t2p_l20501_9ce4412e18_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l20502_d6ac57dde1_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("width")
                        _roots.operands[-1].append(value_11)
                        value_12 = 600.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_10, value_11, value_14)
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("height")
                        _roots.operands[-1].append(value_19)
                        value_20 = 700.0
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_20,))
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_18, value_19, value_22)
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell("useContentSize")
                        _roots.operands[-1].append(value_27)
                        value_28 = True
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_28,))
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_26, value_27, value_30)
                    with _roots.heap.statement_context:
                        value_32 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell("center")
                        _roots.operands[-1].append(value_35)
                        value_36 = True
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_36,))
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_34, value_35, value_38)
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell("resizable")
                        _roots.operands[-1].append(value_43)
                        value_44 = False
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_44,))
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_42, value_43, value_46)
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell("maximizable")
                        _roots.operands[-1].append(value_51)
                        value_52 = False
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_52,))
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_50, value_51, value_54)
                    with _roots.heap.statement_context:
                        value_56 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell("fullscreenable")
                        _roots.operands[-1].append(value_59)
                        value_60 = False
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_60,))
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_58, value_59, value_62)
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("show")
                        _roots.operands[-1].append(value_67)
                        value_68 = False
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_68,))
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_66, value_67, value_70)
                    with _roots.heap.statement_context:
                        value_72 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_72)
                        value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell("title")
                        _roots.operands[-1].append(value_75)
                        value_76 = local_t2p_l20501_9ce4412e18_4.get()
                        _roots.operands[-1].append(value_76)
                        value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell("messages")
                        _roots.operands[-1].append(value_79)
                        value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_78, value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell("welcomeTitle")
                        _roots.operands[-1].append(value_82)
                        value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_81, value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_74, value_75, value_84)
                    with _roots.heap.statement_context:
                        value_86 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_86)
                        value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell("backgroundColor")
                        _roots.operands[-1].append(value_89)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_90 = local_t2p_l20500_3d3f0e83ef_3.get()
                                _roots.operands[-1].append(value_90)
                                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                _roots.operands[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _roots.operands[-1].append(value_92)
                                value_93 = "darwin"
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_93,))
                                _roots.operands[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _roots.operands[-1].append(value_95)
                                value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_92, value_95)
                                value_97 = value_96
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_97,))
                                _roots.operands[-1].append(value_98)
                                local_t2p_l20503_4ec397218f_98 = _roots.bind(_Cell(value_98))
                            value_100 = local_t2p_l20503_4ec397218f_98.get()
                            _roots.operands[-1].append(value_100)
                            value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _roots.operands[-1].append(value_102)
                            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_102)
                            if value_103:
                                value_105 = local_t2p_l20503_4ec397218f_98.get()
                                _roots.operands[-1].append(value_105)
                                value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                _roots.operands[-1].append(value_106)
                                value_104 = value_106
                            else:
                                value_107 = local_t2p_l20500_3d3f0e83ef_3.get()
                                _roots.operands[-1].append(value_107)
                                value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                _roots.operands[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _roots.operands[-1].append(value_109)
                                value_110 = "win32"
                                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_110,))
                                _roots.operands[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _roots.operands[-1].append(value_112)
                                value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_109, value_112)
                                value_114 = value_113
                                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_114,))
                                _roots.operands[-1].append(value_115)
                                value_104 = value_115
                            value_116 = _roots.keep(value_104)
                        value_117 = _Cell(value_116)
                        _roots.operands[-1].append(value_117)
                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_117)
                        if value_118:
                            value_120 = "#00000000"
                            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_120,))
                            _roots.operands[-1].append(value_121)
                            value_119 = value_121
                        else:
                            value_122 = "#FFFFFF"
                            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_122,))
                            _roots.operands[-1].append(value_123)
                            value_119 = value_123
                        value_124 = _Cell(value_119)
                        _roots.operands[-1].append(value_124)
                        value_125 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_88, value_89, value_124)
                    with _roots.heap.statement_context:
                        value_126 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_126)
                        value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                        _roots.operands[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _roots.operands[-1].append(value_128)
                        value_129 = local_t2p_l20500_3d3f0e83ef_3.get()
                        _roots.operands[-1].append(value_129)
                        value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                        _roots.operands[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _roots.operands[-1].append(value_131)
                        value_132 = "darwin"
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_132,))
                        _roots.operands[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _roots.operands[-1].append(value_134)
                        value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_131, value_134)
                        value_136 = value_135
                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_136,))
                        _roots.operands[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _roots.operands[-1].append(value_138)
                        value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_138)
                        if value_139:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_141)
                                    local_t2p_l20504_386eaa86de_141 = _roots.bind(_Cell(value_141))
                                with _roots.heap.statement_context:
                                    value_143 = local_t2p_l20504_386eaa86de_141.get()
                                    _roots.operands[-1].append(value_143)
                                    value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                    _roots.operands[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _roots.operands[-1].append(value_145)
                                    value_146 = _Cell("titleBarStyle")
                                    _roots.operands[-1].append(value_146)
                                    value_147 = "hidden"
                                    value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_147,))
                                    _roots.operands[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _roots.operands[-1].append(value_149)
                                    value_150 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_145, value_146, value_149)
                                with _roots.heap.statement_context:
                                    value_151 = local_t2p_l20504_386eaa86de_141.get()
                                    _roots.operands[-1].append(value_151)
                                    value_152 = _storage._copy_37f69ecb266d05(value_151, False)
                                    _roots.operands[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _roots.operands[-1].append(value_153)
                                    value_154 = _Cell("trafficLightPosition")
                                    _roots.operands[-1].append(value_154)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_155 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                            _roots.operands[-1].append(value_155)
                                            local_t2p_l20505_4f9aa7cc0a_155 = _roots.bind(_Cell(value_155))
                                        with _roots.heap.statement_context:
                                            value_157 = local_t2p_l20505_4f9aa7cc0a_155.get()
                                            _roots.operands[-1].append(value_157)
                                            value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                            _roots.operands[-1].append(value_158)
                                            value_159 = _Cell(value_158)
                                            _roots.operands[-1].append(value_159)
                                            value_160 = _Cell("x")
                                            _roots.operands[-1].append(value_160)
                                            value_161 = 21.0
                                            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_161,))
                                            _roots.operands[-1].append(value_162)
                                            value_163 = _Cell(value_162)
                                            _roots.operands[-1].append(value_163)
                                            value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_159, value_160, value_163)
                                        with _roots.heap.statement_context:
                                            value_165 = local_t2p_l20505_4f9aa7cc0a_155.get()
                                            _roots.operands[-1].append(value_165)
                                            value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                                            _roots.operands[-1].append(value_166)
                                            value_167 = _Cell(value_166)
                                            _roots.operands[-1].append(value_167)
                                            value_168 = _Cell("y")
                                            _roots.operands[-1].append(value_168)
                                            value_169 = 21.0
                                            value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_169,))
                                            _roots.operands[-1].append(value_170)
                                            value_171 = _Cell(value_170)
                                            _roots.operands[-1].append(value_171)
                                            value_172 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_167, value_168, value_171)
                                        value_173 = local_t2p_l20505_4f9aa7cc0a_155.get()
                                        _roots.operands[-1].append(value_173)
                                        value_174 = _storage._copy_37f69ecb266d05(value_173, False)
                                        _roots.operands[-1].append(value_174)
                                        value_175 = _roots.keep(value_174)
                                    value_176 = _Cell(value_175)
                                    _roots.operands[-1].append(value_176)
                                    value_177 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_153, value_154, value_176)
                                with _roots.heap.statement_context:
                                    value_178 = local_t2p_l20504_386eaa86de_141.get()
                                    _roots.operands[-1].append(value_178)
                                    value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                                    _roots.operands[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _roots.operands[-1].append(value_180)
                                    value_181 = _Cell("vibrancy")
                                    _roots.operands[-1].append(value_181)
                                    value_182 = "menu"
                                    value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_182,))
                                    _roots.operands[-1].append(value_183)
                                    value_184 = _Cell(value_183)
                                    _roots.operands[-1].append(value_184)
                                    value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_180, value_181, value_184)
                                with _roots.heap.statement_context:
                                    value_186 = local_t2p_l20504_386eaa86de_141.get()
                                    _roots.operands[-1].append(value_186)
                                    value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                    _roots.operands[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _roots.operands[-1].append(value_188)
                                    value_189 = _Cell("visualEffectState")
                                    _roots.operands[-1].append(value_189)
                                    value_190 = "active"
                                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_190,))
                                    _roots.operands[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _roots.operands[-1].append(value_192)
                                    value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_188, value_189, value_192)
                                value_194 = local_t2p_l20504_386eaa86de_141.get()
                                _roots.operands[-1].append(value_194)
                                value_195 = _storage._copy_37f69ecb266d05(value_194, False)
                                _roots.operands[-1].append(value_195)
                                value_196 = _roots.keep(value_195)
                            value_140 = value_196
                        else:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_197 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_197)
                                    local_t2p_l20506_eb0d4c2e09_197 = _roots.bind(_Cell(value_197))
                                value_199 = local_t2p_l20506_eb0d4c2e09_197.get()
                                _roots.operands[-1].append(value_199)
                                value_200 = _storage._copy_37f69ecb266d05(value_199, False)
                                _roots.operands[-1].append(value_200)
                                value_201 = _roots.keep(value_200)
                            value_140 = value_201
                        value_202 = _Cell(value_140)
                        _roots.operands[-1].append(value_202)
                        value_203 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_128, value_202)
                    with _roots.heap.statement_context:
                        value_204 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_204)
                        value_205 = _storage._copy_37f69ecb266d05(value_204, False)
                        _roots.operands[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _roots.operands[-1].append(value_206)
                        value_207 = local_t2p_l20500_3d3f0e83ef_3.get()
                        _roots.operands[-1].append(value_207)
                        value_208 = _storage._copy_37f69ecb266d05(value_207, False)
                        _roots.operands[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _roots.operands[-1].append(value_209)
                        value_210 = "win32"
                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_210,))
                        _roots.operands[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _roots.operands[-1].append(value_212)
                        value_213 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_209, value_212)
                        value_214 = value_213
                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_214,))
                        _roots.operands[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _roots.operands[-1].append(value_216)
                        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_216)
                        if value_217:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_219 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_219)
                                    local_t2p_l20507_0203878c31_219 = _roots.bind(_Cell(value_219))
                                with _roots.heap.statement_context:
                                    value_221 = local_t2p_l20507_0203878c31_219.get()
                                    _roots.operands[-1].append(value_221)
                                    value_222 = _storage._copy_37f69ecb266d05(value_221, False)
                                    _roots.operands[-1].append(value_222)
                                    value_223 = _Cell(value_222)
                                    _roots.operands[-1].append(value_223)
                                    value_224 = _Cell("titleBarStyle")
                                    _roots.operands[-1].append(value_224)
                                    value_225 = "hidden"
                                    value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_225,))
                                    _roots.operands[-1].append(value_226)
                                    value_227 = _Cell(value_226)
                                    _roots.operands[-1].append(value_227)
                                    value_228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_223, value_224, value_227)
                                with _roots.heap.statement_context:
                                    value_229 = local_t2p_l20507_0203878c31_219.get()
                                    _roots.operands[-1].append(value_229)
                                    value_230 = _storage._copy_37f69ecb266d05(value_229, False)
                                    _roots.operands[-1].append(value_230)
                                    value_231 = _Cell(value_230)
                                    _roots.operands[-1].append(value_231)
                                    value_232 = _Cell("titleBarOverlay")
                                    _roots.operands[-1].append(value_232)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_233 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                            _roots.operands[-1].append(value_233)
                                            local_t2p_l20508_49a0f198ae_233 = _roots.bind(_Cell(value_233))
                                        with _roots.heap.statement_context:
                                            value_235 = local_t2p_l20508_49a0f198ae_233.get()
                                            _roots.operands[-1].append(value_235)
                                            value_236 = _storage._copy_37f69ecb266d05(value_235, False)
                                            _roots.operands[-1].append(value_236)
                                            value_237 = _Cell(value_236)
                                            _roots.operands[-1].append(value_237)
                                            value_238 = _Cell("color")
                                            _roots.operands[-1].append(value_238)
                                            value_239 = "#00000000"
                                            value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_239,))
                                            _roots.operands[-1].append(value_240)
                                            value_241 = _Cell(value_240)
                                            _roots.operands[-1].append(value_241)
                                            value_242 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_237, value_238, value_241)
                                        with _roots.heap.statement_context:
                                            value_243 = local_t2p_l20508_49a0f198ae_233.get()
                                            _roots.operands[-1].append(value_243)
                                            value_244 = _storage._copy_37f69ecb266d05(value_243, False)
                                            _roots.operands[-1].append(value_244)
                                            value_245 = _Cell(value_244)
                                            _roots.operands[-1].append(value_245)
                                            value_246 = _Cell("symbolColor")
                                            _roots.operands[-1].append(value_246)
                                            value_247 = "#0F1115"
                                            value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_247,))
                                            _roots.operands[-1].append(value_248)
                                            value_249 = _Cell(value_248)
                                            _roots.operands[-1].append(value_249)
                                            value_250 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_245, value_246, value_249)
                                        with _roots.heap.statement_context:
                                            value_251 = local_t2p_l20508_49a0f198ae_233.get()
                                            _roots.operands[-1].append(value_251)
                                            value_252 = _storage._copy_37f69ecb266d05(value_251, False)
                                            _roots.operands[-1].append(value_252)
                                            value_253 = _Cell(value_252)
                                            _roots.operands[-1].append(value_253)
                                            value_254 = _Cell("height")
                                            _roots.operands[-1].append(value_254)
                                            value_255 = 42.0
                                            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_255,))
                                            _roots.operands[-1].append(value_256)
                                            value_257 = _Cell(value_256)
                                            _roots.operands[-1].append(value_257)
                                            value_258 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_253, value_254, value_257)
                                        value_259 = local_t2p_l20508_49a0f198ae_233.get()
                                        _roots.operands[-1].append(value_259)
                                        value_260 = _storage._copy_37f69ecb266d05(value_259, False)
                                        _roots.operands[-1].append(value_260)
                                        value_261 = _roots.keep(value_260)
                                    value_262 = _Cell(value_261)
                                    _roots.operands[-1].append(value_262)
                                    value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_231, value_232, value_262)
                                with _roots.heap.statement_context:
                                    value_264 = local_t2p_l20507_0203878c31_219.get()
                                    _roots.operands[-1].append(value_264)
                                    value_265 = _storage._copy_37f69ecb266d05(value_264, False)
                                    _roots.operands[-1].append(value_265)
                                    value_266 = _Cell(value_265)
                                    _roots.operands[-1].append(value_266)
                                    value_267 = _Cell("backgroundMaterial")
                                    _roots.operands[-1].append(value_267)
                                    value_268 = "acrylic"
                                    value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_268,))
                                    _roots.operands[-1].append(value_269)
                                    value_270 = _Cell(value_269)
                                    _roots.operands[-1].append(value_270)
                                    value_271 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_266, value_267, value_270)
                                value_272 = local_t2p_l20507_0203878c31_219.get()
                                _roots.operands[-1].append(value_272)
                                value_273 = _storage._copy_37f69ecb266d05(value_272, False)
                                _roots.operands[-1].append(value_273)
                                value_274 = _roots.keep(value_273)
                            value_218 = value_274
                        else:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_275 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_275)
                                    local_t2p_l20509_0289b44cad_275 = _roots.bind(_Cell(value_275))
                                value_277 = local_t2p_l20509_0289b44cad_275.get()
                                _roots.operands[-1].append(value_277)
                                value_278 = _storage._copy_37f69ecb266d05(value_277, False)
                                _roots.operands[-1].append(value_278)
                                value_279 = _roots.keep(value_278)
                            value_218 = value_279
                        value_280 = _Cell(value_218)
                        _roots.operands[-1].append(value_280)
                        value_281 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_206, value_280)
                    with _roots.heap.statement_context:
                        value_282 = local_t2p_l20502_d6ac57dde1_6.get()
                        _roots.operands[-1].append(value_282)
                        value_283 = _storage._copy_37f69ecb266d05(value_282, False)
                        _roots.operands[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _roots.operands[-1].append(value_284)
                        value_285 = _Cell("webPreferences")
                        _roots.operands[-1].append(value_285)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_286 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_286)
                                local_t2p_l20510_38ffb4b040_286 = _roots.bind(_Cell(value_286))
                            with _roots.heap.statement_context:
                                value_288 = local_t2p_l20510_38ffb4b040_286.get()
                                _roots.operands[-1].append(value_288)
                                value_289 = _storage._copy_37f69ecb266d05(value_288, False)
                                _roots.operands[-1].append(value_289)
                                value_290 = _Cell(value_289)
                                _roots.operands[-1].append(value_290)
                                value_291 = _Cell("preload")
                                _roots.operands[-1].append(value_291)
                                value_292 = _Cell("fileURLToPath")
                                _roots.operands[-1].append(value_292)
                                value_293 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_292)
                                _roots.operands[-1].append(value_293)
                                value_294 = _Cell(value_293)
                                _roots.operands[-1].append(value_294)
                                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_295)
                                value_296 = _Cell(value_295)
                                _roots.operands[-1].append(value_296)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_297 = _Cell("URL")
                                        _roots.operands[-1].append(value_297)
                                        value_298 = _Cell(True)
                                        _roots.operands[-1].append(value_298)
                                        value_299 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_297, value_298)
                                        _roots.operands[-1].append(value_299)
                                        value_300 = _Cell(value_299)
                                        _roots.operands[-1].append(value_300)
                                        def value_301():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_302 = "./preload-welcome.cjs"
                                                    value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_302,))
                                                    _roots.operands[-1].append(value_303)
                                                    value_304 = _Cell(value_303)
                                                    _roots.operands[-1].append(value_304)
                                                    value_305 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                                                    _roots.operands[-1].append(value_305)
                                                    value_306 = _Cell(value_305)
                                                    _roots.operands[-1].append(value_306)
                                                    value_307 = _Cell("file:///sources/deepseek-harness/apps/desktop/src/welcome-window.ts")
                                                    _roots.operands[-1].append(value_307)
                                                    value_308 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleMetaAt_3629____3a1863ad07(state, value_306, value_307)
                                                    _roots.operands[-1].append(value_308)
                                                    value_309 = _Cell(value_308)
                                                    _roots.operands[-1].append(value_309)
                                                    value_310 = _Cell("url")
                                                    _roots.operands[-1].append(value_310)
                                                    value_311 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_309, value_310)
                                                    _roots.operands[-1].append(value_311)
                                                    value_312 = _Cell(value_311)
                                                    _roots.operands[-1].append(value_312)
                                                    value_313 = _roots.keep(_Vector([value_304, value_312], 2))
                                                    local_t2p_l20511_585e907206_313 = _roots.bind(_Cell(value_313))
                                                value_315 = _roots.keep(local_t2p_l20511_585e907206_313)
                                                value_316 = _roots.keep(value_315)
                                            return value_316
                                        value_317 = _roots.keep(value_301())
                                        value_318 = _Cell(value_317)
                                        _roots.operands[-1].append(value_318)
                                        value_319 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_300, value_318)
                                        _roots.operands[-1].append(value_319)
                                        value_320 = _Cell(value_319)
                                        _roots.operands[-1].append(value_320)
                                        value_321 = _roots.keep(_Vector([value_320], 1))
                                        local_t2p_l20512_001e22ba7a_321 = _roots.bind(_Cell(value_321))
                                    value_323 = _roots.keep(local_t2p_l20512_001e22ba7a_321)
                                    value_324 = _roots.keep(value_323)
                                value_325 = _Cell(value_324)
                                _roots.operands[-1].append(value_325)
                                value_326 = _Cell("fileURLToPath")
                                _roots.operands[-1].append(value_326)
                                value_327 = _Cell(True)
                                _roots.operands[-1].append(value_327)
                                value_328 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_294, value_296, value_325, value_326, value_327)
                                _roots.operands[-1].append(value_328)
                                value_329 = _Cell(value_328)
                                _roots.operands[-1].append(value_329)
                                value_330 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_290, value_291, value_329)
                            with _roots.heap.statement_context:
                                value_331 = local_t2p_l20510_38ffb4b040_286.get()
                                _roots.operands[-1].append(value_331)
                                value_332 = _storage._copy_37f69ecb266d05(value_331, False)
                                _roots.operands[-1].append(value_332)
                                value_333 = _Cell(value_332)
                                _roots.operands[-1].append(value_333)
                                value_334 = _Cell("additionalArguments")
                                _roots.operands[-1].append(value_334)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_335 = local_t2p_l20501_9ce4412e18_4.get()
                                        _roots.operands[-1].append(value_335)
                                        value_336 = _storage._copy_37f69ecb266d05(value_335, False)
                                        _roots.operands[-1].append(value_336)
                                        value_337 = _Cell(value_336)
                                        _roots.operands[-1].append(value_337)
                                        value_338 = _Cell("id")
                                        _roots.operands[-1].append(value_338)
                                        value_339 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_337, value_338)
                                        _roots.operands[-1].append(value_339)
                                        value_340 = _Cell(value_339)
                                        _roots.operands[-1].append(value_340)
                                        value_341 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_340)
                                        value_342 = "--dsh-welcome-locale=" + value_341
                                        value_343 = value_342 + ""
                                        value_344 = value_343
                                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_344,))
                                        _roots.operands[-1].append(value_345)
                                        value_346 = _Cell(value_345)
                                        _roots.operands[-1].append(value_346)
                                        value_347 = _roots.keep(_Vector([value_346], 1))
                                        local_t2p_l20513_1fdb6485e8_347 = _roots.bind(_Cell(value_347))
                                    value_349 = _roots.keep(local_t2p_l20513_1fdb6485e8_347)
                                    value_350 = _roots.keep(value_349)
                                value_351 = _Cell(value_350)
                                _roots.operands[-1].append(value_351)
                                value_352 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_351)
                                _roots.operands[-1].append(value_352)
                                value_353 = _Cell(value_352)
                                _roots.operands[-1].append(value_353)
                                value_354 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_333, value_334, value_353)
                            with _roots.heap.statement_context:
                                value_355 = local_t2p_l20510_38ffb4b040_286.get()
                                _roots.operands[-1].append(value_355)
                                value_356 = _storage._copy_37f69ecb266d05(value_355, False)
                                _roots.operands[-1].append(value_356)
                                value_357 = _Cell(value_356)
                                _roots.operands[-1].append(value_357)
                                value_358 = _Cell("nodeIntegration")
                                _roots.operands[-1].append(value_358)
                                value_359 = False
                                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_359,))
                                _roots.operands[-1].append(value_360)
                                value_361 = _Cell(value_360)
                                _roots.operands[-1].append(value_361)
                                value_362 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_357, value_358, value_361)
                            with _roots.heap.statement_context:
                                value_363 = local_t2p_l20510_38ffb4b040_286.get()
                                _roots.operands[-1].append(value_363)
                                value_364 = _storage._copy_37f69ecb266d05(value_363, False)
                                _roots.operands[-1].append(value_364)
                                value_365 = _Cell(value_364)
                                _roots.operands[-1].append(value_365)
                                value_366 = _Cell("contextIsolation")
                                _roots.operands[-1].append(value_366)
                                value_367 = True
                                value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_367,))
                                _roots.operands[-1].append(value_368)
                                value_369 = _Cell(value_368)
                                _roots.operands[-1].append(value_369)
                                value_370 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_365, value_366, value_369)
                            with _roots.heap.statement_context:
                                value_371 = local_t2p_l20510_38ffb4b040_286.get()
                                _roots.operands[-1].append(value_371)
                                value_372 = _storage._copy_37f69ecb266d05(value_371, False)
                                _roots.operands[-1].append(value_372)
                                value_373 = _Cell(value_372)
                                _roots.operands[-1].append(value_373)
                                value_374 = _Cell("sandbox")
                                _roots.operands[-1].append(value_374)
                                value_375 = True
                                value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_375,))
                                _roots.operands[-1].append(value_376)
                                value_377 = _Cell(value_376)
                                _roots.operands[-1].append(value_377)
                                value_378 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_373, value_374, value_377)
                            with _roots.heap.statement_context:
                                value_379 = local_t2p_l20510_38ffb4b040_286.get()
                                _roots.operands[-1].append(value_379)
                                value_380 = _storage._copy_37f69ecb266d05(value_379, False)
                                _roots.operands[-1].append(value_380)
                                value_381 = _Cell(value_380)
                                _roots.operands[-1].append(value_381)
                                value_382 = _Cell("webSecurity")
                                _roots.operands[-1].append(value_382)
                                value_383 = True
                                value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_383,))
                                _roots.operands[-1].append(value_384)
                                value_385 = _Cell(value_384)
                                _roots.operands[-1].append(value_385)
                                value_386 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_381, value_382, value_385)
                            value_387 = local_t2p_l20510_38ffb4b040_286.get()
                            _roots.operands[-1].append(value_387)
                            value_388 = _storage._copy_37f69ecb266d05(value_387, False)
                            _roots.operands[-1].append(value_388)
                            value_389 = _roots.keep(value_388)
                        value_390 = _Cell(value_389)
                        _roots.operands[-1].append(value_390)
                        value_391 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_284, value_285, value_390)
                    value_392 = local_t2p_l20502_d6ac57dde1_6.get()
                    _roots.operands[-1].append(value_392)
                    value_393 = _storage._copy_37f69ecb266d05(value_392, False)
                    _roots.operands[-1].append(value_393)
                    value_394 = _roots.keep(value_393)
                _roots.operands[0].append(value_394)
                return value_394
            try:
                value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_395)
                return value_395
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3 = False
def fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3, unit_5f1acd6a945c, unit_ca9fd11e9478, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5 = False
def fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5(state, local_t2p_l20523_7ab01f47dd_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5, unit_724c510fddfa, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_0428e37eb5 = True
    with state._heap.frame(state, (local_t2p_l20523_7ab01f47dd_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20523_7ab01f47dd_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l20523_7ab01f47dd_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("window_2439")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l20523_7ab01f47dd_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_ca0edf77b1), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_d28bb01b42 = False
def fn_t2p_main_apps_desktop_src_welcome_window_d28bb01b42(state, local_t2p_l20722_0ec06f90a2_0, local_t2p_l20723_32f14b126b_1, local_t2p_l20724_e1ca1c0708_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_d28bb01b42"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_d28bb01b42, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_d28bb01b42:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_d28bb01b42 = True
    with state._heap.frame(state, (local_t2p_l20722_0ec06f90a2_0, local_t2p_l20723_32f14b126b_1, local_t2p_l20724_e1ca1c0708_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20724_e1ca1c0708_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d = False
def fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d(state, local_t2p_l20776_51af1baa29_0, local_t2p_l20777_1fb79f6267_1, local_t2p_l20778_0f900b56b1_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d, unit_69df59563998, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e30146f78d = True
    with state._heap.frame(state, (local_t2p_l20776_51af1baa29_0, local_t2p_l20777_1fb79f6267_1, local_t2p_l20778_0f900b56b1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20778_0f900b56b1_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20776_51af1baa29_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20777_1fb79f6267_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99, invoke, clone, state._function_code(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_695ffa3afd = False
def fn_t2p_main_apps_desktop_src_welcome_window_695ffa3afd(state, local_t2p_l20799_aaad046b09_0, local_t2p_l20800_9205b7af24_1, local_t2p_l20801_3938e26ebe_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_695ffa3afd"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_695ffa3afd, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_695ffa3afd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_695ffa3afd = True
    with state._heap.frame(state, (local_t2p_l20799_aaad046b09_0, local_t2p_l20800_9205b7af24_1, local_t2p_l20801_3938e26ebe_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20801_3938e26ebe_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20801_3938e26ebe_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_aa09629193 = False
def fn_t2p_main_apps_desktop_src_welcome_window_aa09629193(state, local_t2p_l20857_dcc0260075_0, local_t2p_l20858_343ba8e0d4_1, local_t2p_l20859_5fefc09fa4_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_aa09629193"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa09629193, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa09629193:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_aa09629193 = True
    with state._heap.frame(state, (local_t2p_l20857_dcc0260075_0, local_t2p_l20858_343ba8e0d4_1, local_t2p_l20859_5fefc09fa4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20859_5fefc09fa4_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7 = False
def fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7(state, local_t2p_l20860_fc8d190c67_0, local_t2p_l20861_e31c7243a0_1, local_t2p_l20862_1f0497d16d_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_bfbfff21b7 = True
    with state._heap.frame(state, (local_t2p_l20860_fc8d190c67_0, local_t2p_l20861_e31c7243a0_1, local_t2p_l20862_1f0497d16d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20862_1f0497d16d_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20862_1f0497d16d_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_86edd90f76 = False
def fn_t2p_main_apps_desktop_src_welcome_window_86edd90f76(state, local_t2p_l20883_91341cf77d_0, local_t2p_l20884_a804b2886f_1, local_t2p_l20885_d9aa8ea2a9_2, local_t2p_l20886_552d96b591_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_86edd90f76"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_86edd90f76, unit_978244ecfe9e, unit_a28d0c353178, unit_b2bd8b789688
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_86edd90f76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_86edd90f76 = True
    with state._heap.frame(state, (local_t2p_l20883_91341cf77d_0, local_t2p_l20884_a804b2886f_1, local_t2p_l20885_d9aa8ea2a9_2, local_t2p_l20886_552d96b591_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20885_d9aa8ea2a9_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20886_552d96b591_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l20887_e14072b054_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l20887_e14072b054_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:4229:4234:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l20886_552d96b591_3.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_15, value_16, value_21)
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l20887_e14072b054_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("event_4229")
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell("event")
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(True)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_24, value_25, value_26, value_27)
                        with _roots.heap.statement_context:
                            value_29 = local_t2p_l20887_e14072b054_10.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = local_t2p_l20883_91341cf77d_0.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = local_t2p_l20884_a804b2886f_1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            def value_35(capture0, capture1):
                                def invoke(argument2):
                                    return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_36 = capture0.get()
                                    value_37 = _Cell(value_36)
                                    value_38 = capture1.get()
                                    value_39 = _Cell(value_38)
                                    return value_35(value_37, value_39)
                                return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_9ebdb3dcf8), (state, capture0, capture1,))
                            value_40 = _roots.keep(value_35(value_32, value_34))
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_30, value_41)
                            _roots.operands[-1].append(value_42)
                            raise _Return(value_42)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20888_52741b27ca_42 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l20887_e14072b054_10.get()
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = local_t2p_l20888_52741b27ca_42.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_45, value_48)
                                with _roots.heap.statement_context:
                                    value_50 = local_t2p_l20887_e14072b054_10.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_51)
                                    _roots.operands[-1].append(value_52)
                                    raise _Return(value_52)
                        else:
                            raise
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            pass
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_dcd00d61f2 = False
def fn_t2p_main_apps_desktop_src_welcome_window_dcd00d61f2(state, local_t2p_l21002_dfc3fd18be_0, local_t2p_l21003_1a0a5e7356_1, local_t2p_l21004_6b9d10c32f_2, local_t2p_l21005_4d6d7b4622_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_dcd00d61f2"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_dcd00d61f2, unit_724c510fddfa, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_dcd00d61f2:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_dcd00d61f2 = True
    with state._heap.frame(state, (local_t2p_l21002_dfc3fd18be_0, local_t2p_l21003_1a0a5e7356_1, local_t2p_l21004_6b9d10c32f_2, local_t2p_l21005_4d6d7b4622_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21004_6b9d10c32f_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21005_4d6d7b4622_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l21006_1d6513fe65_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l21006_1d6513fe65_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:3403:3408:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l21005_4d6d7b4622_3.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_15, value_16, value_21)
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l21006_1d6513fe65_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("@t2:async:3410:3428:parameterInput")
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l21005_4d6d7b4622_3.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(1.0)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_27, value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_24, value_25, value_30)
                        with _roots.heap.statement_context:
                            value_32 = local_t2p_l21006_1d6513fe65_10.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("@t2:async:3430:3449:parameterInput")
                            _roots.operands[-1].append(value_34)
                            value_35 = local_t2p_l21005_4d6d7b4622_3.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(2.0)
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_36, value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_33, value_34, value_39)
                        with _roots.heap.statement_context:
                            value_41 = local_t2p_l21006_1d6513fe65_10.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("event_3403")
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell("event")
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(True)
                            _roots.operands[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_42, value_43, value_44, value_45)
                        with _roots.heap.statement_context:
                            value_47 = local_t2p_l21006_1d6513fe65_10.get()
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell("eventName_3410")
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell("eventName")
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell(True)
                            _roots.operands[-1].append(value_51)
                            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_48, value_49, value_50, value_51)
                        with _roots.heap.statement_context:
                            value_53 = local_t2p_l21006_1d6513fe65_10.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = _Cell("attributes_3430")
                            _roots.operands[-1].append(value_55)
                            value_56 = _Cell("attributes")
                            _roots.operands[-1].append(value_56)
                            value_57 = _Cell(True)
                            _roots.operands[-1].append(value_57)
                            value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_54, value_55, value_56, value_57)
                        with _roots.heap.statement_context:
                            value_59 = local_t2p_l21006_1d6513fe65_10.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = local_t2p_l21002_dfc3fd18be_0.get()
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _roots.operands[-1].append(value_62)
                            value_63 = local_t2p_l21003_1a0a5e7356_1.get()
                            _roots.operands[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _roots.operands[-1].append(value_64)
                            def value_65(capture0, capture1):
                                def invoke(argument2):
                                    return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_66 = capture0.get()
                                    value_67 = _Cell(value_66)
                                    value_68 = capture1.get()
                                    value_69 = _Cell(value_68)
                                    return value_65(value_67, value_69)
                                return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_7d3e68e030), (state, capture0, capture1,))
                            value_70 = _roots.keep(value_65(value_62, value_64))
                            value_71 = _Cell(value_70)
                            _roots.operands[-1].append(value_71)
                            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_60, value_71)
                            _roots.operands[-1].append(value_72)
                            raise _Return(value_72)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21007_63a6992041_72 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_74 = local_t2p_l21006_1d6513fe65_10.get()
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = local_t2p_l21007_63a6992041_72.get()
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                    _roots.operands[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _roots.operands[-1].append(value_78)
                                    value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_75, value_78)
                                with _roots.heap.statement_context:
                                    value_80 = local_t2p_l21006_1d6513fe65_10.get()
                                    _roots.operands[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_81)
                                    _roots.operands[-1].append(value_82)
                                    raise _Return(value_82)
                        else:
                            raise
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            pass
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93 = False
def fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93(state, local_t2p_l21054_e73746c571_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93, unit_6cc3b33a9887, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_f4ed6c3c93 = True
    with state._heap.frame(state, (local_t2p_l21054_e73746c571_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l21054_e73746c571_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("disposeHandlers_2531")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21054_e73746c571_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l21054_e73746c571_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_9ae0632700), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value
