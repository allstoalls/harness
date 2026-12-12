# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_apps_desktop_src_client_WelcomePage_tsx__716af9df41 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__716af9df41(state, local_t2p_l17733_67896f7796_0, local_t2p_l17734_557bda0ca5_1, local_t2p_l17735_2f77994985_2, local_t2p_l17736_b751f1fd3c_3, local_t2p_l17737_8d79cf2ea3_4, local_t2p_l17738_cc6b0007b0_5, local_t2p_l17739_ed3a9178fd_6, local_t2p_l17740_f305b1af28_7, local_t2p_l17741_7683182040_8, local_t2p_l17742_81259c3567_9, local_t2p_l17743_1d602ecb0b_10):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__716af9df41"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__716af9df41, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__716af9df41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__716af9df41 = True
    with state._heap.frame(state, (local_t2p_l17733_67896f7796_0, local_t2p_l17734_557bda0ca5_1, local_t2p_l17735_2f77994985_2, local_t2p_l17736_b751f1fd3c_3, local_t2p_l17737_8d79cf2ea3_4, local_t2p_l17738_cc6b0007b0_5, local_t2p_l17739_ed3a9178fd_6, local_t2p_l17740_f305b1af28_7, local_t2p_l17741_7683182040_8, local_t2p_l17742_81259c3567_9, local_t2p_l17743_1d602ecb0b_10,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l17733_67896f7796_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("current")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = "key"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_18, value_21)
                        value_23 = value_22
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_23,))
                        _roots.operands[-1].append(value_24)
                        local_t2p_l17744_bb6a3a3817_24 = _roots.bind(_Cell(value_24))
                    value_26 = local_t2p_l17744_bb6a3a3817_24.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_28)
                    if value_29:
                        value_31 = local_t2p_l17744_bb6a3a3817_24.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _roots.operands[-1].append(value_32)
                        value_30 = value_32
                    else:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l17743_1d602ecb0b_10.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell("attempt")
                                _roots.operands[-1].append(value_36)
                                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_38, value_40)
                                value_42 = value_41
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_42,))
                                _roots.operands[-1].append(value_43)
                                local_t2p_l17745_260e56b52f_43 = _roots.bind(_Cell(value_43))
                            value_45 = local_t2p_l17745_260e56b52f_43.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_47)
                            if value_48:
                                value_50 = local_t2p_l17733_67896f7796_0.get()
                                _roots.operands[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell("current")
                                _roots.operands[-1].append(value_54)
                                value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_53, value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = "entry"
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_57,))
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_56, value_59)
                                value_61 = value_60
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_61,))
                                _roots.operands[-1].append(value_62)
                                value_49 = value_62
                            else:
                                value_63 = local_t2p_l17745_260e56b52f_43.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                _roots.operands[-1].append(value_64)
                                value_49 = value_64
                            value_65 = _roots.keep(value_49)
                        value_30 = value_65
                    value_66 = _roots.keep(value_30)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_67)
                if value_68:
                    try:
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_69)
                        return value_69
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l17735_2f77994985_2.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_71)
                        _roots.operands[-1].append(value_72)
                        local_t2p_l17746_aa93a65b5b_72 = _roots.bind(_Cell(value_72))
                    try:
                        value_74 = "current"
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_74,))
                        local_t2p_l17747_4eb81d5229_75 = _roots.bind(_Cell(value_75))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_77 = local_t2p_l17743_1d602ecb0b_10.get()
                            _roots.operands[-1].append(value_77)
                            value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                            _roots.operands[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell("attempt")
                            _roots.operands[-1].append(value_80)
                            value_81 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_79, value_80)
                            _roots.operands[-1].append(value_81)
                            local_t2p_l17748_94d75562f8_81 = _roots.bind(_Cell(value_81))
                        with _roots.heap.statement_context:
                            value_83 = local_t2p_l17746_aa93a65b5b_72.get()
                            _roots.operands[-1].append(value_83)
                            value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                            _roots.operands[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _roots.operands[-1].append(value_85)
                            value_86 = local_t2p_l17747_4eb81d5229_75.get()
                            _roots.operands[-1].append(value_86)
                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _roots.operands[-1].append(value_88)
                            value_89 = local_t2p_l17748_94d75562f8_81.get()
                            _roots.operands[-1].append(value_89)
                            value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                            _roots.operands[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell(True)
                            _roots.operands[-1].append(value_92)
                            value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_85, value_88, value_91, value_92)
                        value_94 = local_t2p_l17748_94d75562f8_81.get()
                        _roots.operands[-1].append(value_94)
                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                        _roots.operands[-1].append(value_95)
                        value_96 = _roots.keep(value_95)
                    value_97 = _roots.keep(value_96)
            with _roots.heap.statement_context:
                value_98 = local_t2p_l17734_557bda0ca5_1.get()
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_99)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_104 = local_t2p_l17743_1d602ecb0b_10.get()
                        _roots.operands[-1].append(value_104)
                        value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                        _roots.operands[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _roots.operands[-1].append(value_106)
                        value_107 = _Cell("attempt")
                        _roots.operands[-1].append(value_107)
                        value_108 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_106, value_107)
                        _roots.operands[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _roots.operands[-1].append(value_109)
                        value_110 = _roots.keep(_Vector([value_109], 1))
                        local_t2p_l17749_194d9ac2a8_110 = _roots.bind(_Cell(value_110))
                    value_112 = _roots.keep(local_t2p_l17749_194d9ac2a8_110)
                    value_113 = _roots.keep(value_112)
                value_114 = _Cell(value_113)
                _roots.operands[-1].append(value_114)
                value_115 = _Cell("setAttempt")
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(True)
                _roots.operands[-1].append(value_116)
                value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_101, value_103, value_114, value_115, value_116)
                _roots.operands[-1].append(value_117)
            with _roots.heap.statement_context:
                value_118 = local_t2p_l17736_b751f1fd3c_3.get()
                _roots.operands[-1].append(value_118)
                value_119 = _Cell(value_118)
                _roots.operands[-1].append(value_119)
                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_119)
                _roots.operands[-1].append(value_120)
                value_121 = _Cell(value_120)
                _roots.operands[-1].append(value_121)
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_122)
                value_123 = _Cell(value_122)
                _roots.operands[-1].append(value_123)
                with _roots.heap.scope_context:
                    try:
                        value_124 = False
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_124,))
                        value_126 = _Cell(value_125)
                        value_127 = _Vector([value_126], 1)
                        local_t2p_l17750_6907f851c6_127 = _roots.bind(_Cell(value_127))
                    finally:
                        _roots.heap.poll()
                    value_129 = _roots.keep(local_t2p_l17750_6907f851c6_127)
                    value_130 = _roots.keep(value_129)
                value_131 = _Cell(value_130)
                _roots.operands[-1].append(value_131)
                value_132 = _Cell("setStarting")
                _roots.operands[-1].append(value_132)
                value_133 = _Cell(True)
                _roots.operands[-1].append(value_133)
                value_134 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_121, value_123, value_131, value_132, value_133)
                _roots.operands[-1].append(value_134)
            with _roots.heap.statement_context:
                value_135 = local_t2p_l17737_8d79cf2ea3_4.get()
                _roots.operands[-1].append(value_135)
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_136)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_139)
                value_140 = _Cell(value_139)
                _roots.operands[-1].append(value_140)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_141)
                                local_t2p_l17751_6c911f2be2_141 = _roots.bind(_Cell(value_141))
                            with _roots.heap.statement_context:
                                value_143 = local_t2p_l17751_6c911f2be2_141.get()
                                _roots.operands[-1].append(value_143)
                                value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                _roots.operands[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _roots.operands[-1].append(value_145)
                                value_146 = _Cell("status")
                                _roots.operands[-1].append(value_146)
                                value_147 = "idle"
                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_147,))
                                _roots.operands[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _roots.operands[-1].append(value_149)
                                value_150 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_145, value_146, value_149)
                            value_151 = local_t2p_l17751_6c911f2be2_141.get()
                            _roots.operands[-1].append(value_151)
                            value_152 = _storage._copy_37f69ecb266d05(value_151, False)
                            _roots.operands[-1].append(value_152)
                            value_153 = _roots.keep(value_152)
                        value_154 = _Cell(value_153)
                        _roots.operands[-1].append(value_154)
                        value_155 = _roots.keep(_Vector([value_154], 1))
                        local_t2p_l17752_de868370b0_155 = _roots.bind(_Cell(value_155))
                    value_157 = _roots.keep(local_t2p_l17752_de868370b0_155)
                    value_158 = _roots.keep(value_157)
                value_159 = _Cell(value_158)
                _roots.operands[-1].append(value_159)
                value_160 = _Cell("setCopyFeedback")
                _roots.operands[-1].append(value_160)
                value_161 = _Cell(True)
                _roots.operands[-1].append(value_161)
                value_162 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_138, value_140, value_159, value_160, value_161)
                _roots.operands[-1].append(value_162)
            with _roots.heap.statement_context:
                value_163 = local_t2p_l17738_cc6b0007b0_5.get()
                _roots.operands[-1].append(value_163)
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_164)
                _roots.operands[-1].append(value_165)
                value_166 = _Cell(value_165)
                _roots.operands[-1].append(value_166)
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(value_167)
                _roots.operands[-1].append(value_168)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_169 = local_t2p_l17743_1d602ecb0b_10.get()
                                _roots.operands[-1].append(value_169)
                                value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                _roots.operands[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _roots.operands[-1].append(value_171)
                                value_172 = _Cell("attempt")
                                _roots.operands[-1].append(value_172)
                                value_173 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_171, value_172)
                                _roots.operands[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _roots.operands[-1].append(value_174)
                                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                _roots.operands[-1].append(value_175)
                                value_176 = _Cell(value_175)
                                _roots.operands[-1].append(value_176)
                                value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_174, value_176)
                                value_178 = value_177
                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_178,))
                                _roots.operands[-1].append(value_179)
                                local_t2p_l17753_da6ca5ddae_179 = _roots.bind(_Cell(value_179))
                            value_181 = local_t2p_l17753_da6ca5ddae_179.get()
                            _roots.operands[-1].append(value_181)
                            value_182 = _storage._copy_37f69ecb266d05(value_181, False)
                            _roots.operands[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _roots.operands[-1].append(value_183)
                            value_184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_183)
                            if value_184:
                                value_186 = local_t2p_l17753_da6ca5ddae_179.get()
                                _roots.operands[-1].append(value_186)
                                value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                _roots.operands[-1].append(value_187)
                                value_185 = value_187
                            else:
                                value_188 = local_t2p_l17743_1d602ecb0b_10.get()
                                _roots.operands[-1].append(value_188)
                                value_189 = _storage._copy_37f69ecb266d05(value_188, False)
                                _roots.operands[-1].append(value_189)
                                value_190 = _Cell(value_189)
                                _roots.operands[-1].append(value_190)
                                value_191 = _Cell("attempt")
                                _roots.operands[-1].append(value_191)
                                value_192 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_190, value_191)
                                _roots.operands[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _roots.operands[-1].append(value_193)
                                value_194 = _Cell("phase")
                                _roots.operands[-1].append(value_194)
                                value_195 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_193, value_194)
                                _roots.operands[-1].append(value_195)
                                value_196 = _Cell(value_195)
                                _roots.operands[-1].append(value_196)
                                value_197 = "cancelled"
                                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_197,))
                                _roots.operands[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _roots.operands[-1].append(value_199)
                                value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_196, value_199)
                                value_201 = value_200
                                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_201,))
                                _roots.operands[-1].append(value_202)
                                value_185 = value_202
                            value_203 = _roots.keep(value_185)
                        value_204 = _Cell(value_203)
                        _roots.operands[-1].append(value_204)
                        value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_204)
                        if value_205:
                            value_207 = "entry"
                            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_207,))
                            _roots.operands[-1].append(value_208)
                            value_206 = value_208
                        else:
                            value_209 = "account"
                            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_209,))
                            _roots.operands[-1].append(value_210)
                            value_206 = value_210
                        value_211 = _Cell(value_206)
                        _roots.operands[-1].append(value_211)
                        value_212 = _roots.keep(_Vector([value_211], 1))
                        local_t2p_l17754_e69d5005a7_212 = _roots.bind(_Cell(value_212))
                    value_214 = _roots.keep(local_t2p_l17754_e69d5005a7_212)
                    value_215 = _roots.keep(value_214)
                value_216 = _Cell(value_215)
                _roots.operands[-1].append(value_216)
                value_217 = _Cell("navigate")
                _roots.operands[-1].append(value_217)
                value_218 = _Cell(True)
                _roots.operands[-1].append(value_218)
                value_219 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_166, value_168, value_216, value_217, value_218)
                _roots.operands[-1].append(value_219)
            try:
                value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_220)
                return value_220
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0(state, local_t2p_l17870_4073b7fccb_0, local_t2p_l17871_0d20d48206_1, local_t2p_l17872_26e767d860_2, local_t2p_l17873_1db4159f11_3, local_t2p_l17874_f719f028ce_4, local_t2p_l17875_6792897864_5, local_t2p_l17876_15800f32f2_6, local_t2p_l17877_6e9e0dafc6_7, local_t2p_l17878_83cb081f3c_8, local_t2p_l17879_bfe8f51e17_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0, unit_8bbb157562b1, unit_a28d0c353178, unit_fccad12361b2
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_2 as unit_fccad12361b2
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0308e21ae0 = True
    with state._heap.frame(state, (local_t2p_l17870_4073b7fccb_0, local_t2p_l17871_0d20d48206_1, local_t2p_l17872_26e767d860_2, local_t2p_l17873_1db4159f11_3, local_t2p_l17874_f719f028ce_4, local_t2p_l17875_6792897864_5, local_t2p_l17876_15800f32f2_6, local_t2p_l17877_6e9e0dafc6_7, local_t2p_l17878_83cb081f3c_8, local_t2p_l17879_bfe8f51e17_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l17879_bfe8f51e17_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17877_6e9e0dafc6_7.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("current")
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_12, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l17879_bfe8f51e17_9.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l17870_4073b7fccb_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l17871_0d20d48206_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l17872_26e767d860_2.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l17873_1db4159f11_3.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l17874_f719f028ce_4.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l17875_6792897864_5.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l17876_15800f32f2_6.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l17877_6e9e0dafc6_7.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l17878_83cb081f3c_8.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8294927049(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _storage._copy_37f69ecb266d05(value_43, True)
                        value_45 = _Cell(value_44)
                        value_46 = capture1.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture2.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture3.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture4.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture5.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture6.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture7.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture8.get()
                        value_61 = _Cell(value_60)
                        return value_42(value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61)
                    return _Function(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8294927049, invoke, clone, state._function_code(unit_fccad12361b2.fn_apps_desktop_src_client_WelcomePage_tsx__8294927049), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_62 = _roots.keep(value_42(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_63)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb = False
def fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb(state, local_t2p_l18076_f8f680fe6c_0, local_t2p_l18077_0489a28b01_1, local_t2p_l18078_69aa78931e_2, local_t2p_l18079_7057ceac02_3, local_t2p_l18080_d28f57acaa_4, local_t2p_l18081_538ea4fb82_5, local_t2p_l18082_2fb77294f2_6, local_t2p_l18083_ce942ef7cc_7, local_t2p_l18084_09e5bce0dc_8, local_t2p_l18085_ab6e995eb4_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb, unit_740b8e740103, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__85321b2ebb = True
    with state._heap.frame(state, (local_t2p_l18076_f8f680fe6c_0, local_t2p_l18077_0489a28b01_1, local_t2p_l18078_69aa78931e_2, local_t2p_l18079_7057ceac02_3, local_t2p_l18080_d28f57acaa_4, local_t2p_l18081_538ea4fb82_5, local_t2p_l18082_2fb77294f2_6, local_t2p_l18083_ce942ef7cc_7, local_t2p_l18084_09e5bce0dc_8, local_t2p_l18085_ab6e995eb4_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18080_d28f57acaa_4.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l18085_ab6e995eb4_9.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell("value_3719")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_18, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = ""
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_22,))
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_21, value_24)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_26,))
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_28)
                        if value_29:
                            value_31 = local_t2p_l18077_0489a28b01_1.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("welcomeKeyBlank")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_30 = value_36
                        else:
                            value_37 = local_t2p_l18077_0489a28b01_1.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("welcomeKeyInvalid")
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_40, value_41)
                            _roots.operands[-1].append(value_42)
                            value_30 = value_42
                        value_43 = _Cell(value_30)
                        _roots.operands[-1].append(value_43)
                        value_44 = _roots.keep(_Vector([value_43], 1))
                        local_t2p_l18086_b70ea7d88c_44 = _roots.bind(_Cell(value_44))
                    value_46 = _roots.keep(local_t2p_l18086_b70ea7d88c_44)
                    value_47 = _roots.keep(value_46)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell("setError")
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(True)
                _roots.operands[-1].append(value_50)
                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_14, value_16, value_48, value_49, value_50)
                _roots.operands[-1].append(value_51)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l18085_ab6e995eb4_9.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l18076_f8f680fe6c_0.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l18077_0489a28b01_1.get()
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l18078_69aa78931e_2.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l18079_7057ceac02_3.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = local_t2p_l18080_d28f57acaa_4.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l18081_538ea4fb82_5.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l18082_2fb77294f2_6.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l18083_ce942ef7cc_7.get()
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = local_t2p_l18084_09e5bce0dc_8.get()
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                def value_73(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _storage._copy_37f69ecb266d05(value_74, True)
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture2.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture3.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture4.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture5.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture6.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture7.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture8.get()
                        value_92 = _Cell(value_91)
                        return value_73(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92)
                    return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1be5f86b53), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_93 = _roots.keep(value_73(value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72))
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_53, value_94)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114(state, local_t2p_l18239_09b7b84e61_0, local_t2p_l18240_0952d96edf_1, local_t2p_l18241_c58ae5d6ce_2, local_t2p_l18242_86b24582d3_3, local_t2p_l18243_ca02a8b940_4, local_t2p_l18244_789ab02c52_5, local_t2p_l18245_d64269f3ee_6, local_t2p_l18246_b049733c30_7, local_t2p_l18247_1c90d98a95_8, local_t2p_l18248_98b7aa81ba_9) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114, unit_6262122d0ea1, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_8 as unit_6262122d0ea1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__5f91c23114 = True
    with state._heap.frame(state, (local_t2p_l18239_09b7b84e61_0, local_t2p_l18240_0952d96edf_1, local_t2p_l18241_c58ae5d6ce_2, local_t2p_l18242_86b24582d3_3, local_t2p_l18243_ca02a8b940_4, local_t2p_l18244_789ab02c52_5, local_t2p_l18245_d64269f3ee_6, local_t2p_l18246_b049733c30_7, local_t2p_l18247_1c90d98a95_8, local_t2p_l18248_98b7aa81ba_9,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l18248_98b7aa81ba_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("event_3579")
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l18248_98b7aa81ba_9.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_12, value_13, value_17)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l18248_98b7aa81ba_9.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18239_09b7b84e61_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l18240_0952d96edf_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l18241_c58ae5d6ce_2.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l18242_86b24582d3_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l18243_ca02a8b940_4.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18244_789ab02c52_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18245_d64269f3ee_6.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18246_b049733c30_7.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l18247_1c90d98a95_8.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke(argument9):
                        return unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _storage._copy_37f69ecb266d05(value_41, True)
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        return value_40(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725, invoke, clone, state._function_code(unit_6262122d0ea1.fn_apps_desktop_src_client_WelcomePage_tsx__38344e8725), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_60 = _roots.keep(value_40(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_61)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__e07d4eecbd = False
def fn_apps_desktop_src_client_WelcomePage_tsx__e07d4eecbd(state, local_t2p_l18382_6e19cdfe97_0, local_t2p_l18383_858a1aa408_1, local_t2p_l18384_8692de0701_2, local_t2p_l18385_a6ab3ae93e_3, local_t2p_l18386_00ce8cdde2_4, local_t2p_l18387_78249cf2c1_5, local_t2p_l18388_b92e06049f_6, local_t2p_l18389_d7c3efc170_7) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__e07d4eecbd"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e07d4eecbd, unit_740b8e740103, unit_87b3dfcaf4a2, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e07d4eecbd:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_9 as unit_87b3dfcaf4a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__e07d4eecbd = True
    with state._heap.frame(state, (local_t2p_l18382_6e19cdfe97_0, local_t2p_l18383_858a1aa408_1, local_t2p_l18384_8692de0701_2, local_t2p_l18385_a6ab3ae93e_3, local_t2p_l18386_00ce8cdde2_4, local_t2p_l18387_78249cf2c1_5, local_t2p_l18388_b92e06049f_6, local_t2p_l18389_d7c3efc170_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l18389_d7c3efc170_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_12)
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l18389_d7c3efc170_7.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l18382_6e19cdfe97_0.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18383_858a1aa408_1.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18384_8692de0701_2.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18385_a6ab3ae93e_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l18386_00ce8cdde2_4.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l18387_78249cf2c1_5.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l18388_b92e06049f_6.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        def value_31(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _storage._copy_37f69ecb266d05(value_32, True)
                                value_34 = _Cell(value_33)
                                value_35 = capture1.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture2.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture3.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture4.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture5.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture6.get()
                                value_46 = _Cell(value_45)
                                return value_31(value_34, value_36, value_38, value_40, value_42, value_44, value_46)
                            return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__1aa9907c7b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_47 = _roots.keep(value_31(value_18, value_20, value_22, value_24, value_26, value_28, value_30))
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_15, value_48)
                else:
                    with _roots.heap.statement_context:
                        value_50 = local_t2p_l18389_d7c3efc170_7.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = local_t2p_l18382_6e19cdfe97_0.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = local_t2p_l18383_858a1aa408_1.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18384_8692de0701_2.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = local_t2p_l18385_a6ab3ae93e_3.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = local_t2p_l18386_00ce8cdde2_4.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l18387_78249cf2c1_5.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = local_t2p_l18388_b92e06049f_6.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7):
                                return unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                            def clone():
                                value_68 = capture0.get()
                                value_69 = _storage._copy_37f69ecb266d05(value_68, True)
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture3.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture4.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture5.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture6.get()
                                value_82 = _Cell(value_81)
                                return value_67(value_70, value_72, value_74, value_76, value_78, value_80, value_82)
                            return _Function(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937, invoke, clone, state._function_code(unit_87b3dfcaf4a2.fn_apps_desktop_src_client_WelcomePage_tsx__ec3e483937), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_83 = _roots.keep(value_67(value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_84)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a = False
def fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a(state, local_t2p_l18515_218ad880bb_0, local_t2p_l18516_be8c13d374_1, local_t2p_l18517_4b590ce7cb_2, local_t2p_l18518_1748948027_3, local_t2p_l18519_e46bebf8f9_4, local_t2p_l18520_a4e50042bf_5, local_t2p_l18521_a4ab6b0c0b_6, local_t2p_l18522_84e9dd1af7_7, local_t2p_l18523_630807ce5d_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a, unit_8bbb157562b1, unit_a28d0c353178, unit_bb8e3355b0d6, unit_d79bc5f7d0bd
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__beb1640d7a = True
    with state._heap.frame(state, (local_t2p_l18515_218ad880bb_0, local_t2p_l18516_be8c13d374_1, local_t2p_l18517_4b590ce7cb_2, local_t2p_l18518_1748948027_3, local_t2p_l18519_e46bebf8f9_4, local_t2p_l18520_a4e50042bf_5, local_t2p_l18521_a4ab6b0c0b_6, local_t2p_l18522_84e9dd1af7_7, local_t2p_l18523_630807ce5d_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18518_1748948027_3.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = False
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                        value_18 = _Cell(value_17)
                        value_19 = _Vector([value_18], 1)
                        local_t2p_l18524_18ecbe735d_19 = _roots.bind(_Cell(value_19))
                    finally:
                        _roots.heap.poll()
                    value_21 = _roots.keep(local_t2p_l18524_18ecbe735d_19)
                    value_22 = _roots.keep(value_21)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("setStarting")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(True)
                _roots.operands[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_13, value_15, value_23, value_24, value_25)
                _roots.operands[-1].append(value_26)
            with _roots.heap.statement_context:
                value_27 = local_t2p_l18523_630807ce5d_8.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l18515_218ad880bb_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l18516_be8c13d374_1.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l18517_4b590ce7cb_2.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l18518_1748948027_3.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l18519_e46bebf8f9_4.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l18520_a4e50042bf_5.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l18521_a4ab6b0c0b_6.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l18522_84e9dd1af7_7.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                def value_46(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _storage._copy_37f69ecb266d05(value_47, True)
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture3.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture4.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture5.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture6.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture7.get()
                        value_63 = _Cell(value_62)
                        return value_46(value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_64 = _roots.keep(value_46(value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45))
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_28, value_65)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4(state, local_t2p_l18563_286ccf319c_0, local_t2p_l18564_c8d9bb80b4_1, local_t2p_l18565_dadc12a511_2, local_t2p_l18566_e0ec4b25ee_3, local_t2p_l18567_803e548a5e_4, local_t2p_l18568_fa83188864_5, local_t2p_l18569_7ba0cd5594_6, local_t2p_l18570_d8d447dfad_7, local_t2p_l18571_b1319dbbb2_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4, unit_433b077bddaa, unit_978244ecfe9e, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d594ed34d4 = True
    with state._heap.frame(state, (local_t2p_l18563_286ccf319c_0, local_t2p_l18564_c8d9bb80b4_1, local_t2p_l18565_dadc12a511_2, local_t2p_l18566_e0ec4b25ee_3, local_t2p_l18567_803e548a5e_4, local_t2p_l18568_fa83188864_5, local_t2p_l18569_7ba0cd5594_6, local_t2p_l18570_d8d447dfad_7, local_t2p_l18571_b1319dbbb2_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18571_b1319dbbb2_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_13)
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l18571_b1319dbbb2_8.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l18563_286ccf319c_0.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l18564_c8d9bb80b4_1.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l18565_dadc12a511_2.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l18566_e0ec4b25ee_3.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = local_t2p_l18567_803e548a5e_4.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l18568_fa83188864_5.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l18569_7ba0cd5594_6.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l18570_d8d447dfad_7.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        def value_34(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                            def invoke(argument8):
                                return unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                            def clone():
                                value_35 = capture0.get()
                                value_36 = _storage._copy_37f69ecb266d05(value_35, True)
                                value_37 = _Cell(value_36)
                                value_38 = capture1.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture2.get()
                                value_41 = _Cell(value_40)
                                value_42 = capture3.get()
                                value_43 = _Cell(value_42)
                                value_44 = capture4.get()
                                value_45 = _Cell(value_44)
                                value_46 = capture5.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture6.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture7.get()
                                value_51 = _Cell(value_50)
                                return value_34(value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                            return _Function(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360, invoke, clone, state._function_code(unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__0985d57360), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                        value_52 = _roots.keep(value_34(value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33))
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_16, value_53)
                else:
                    with _roots.heap.statement_context:
                        value_55 = local_t2p_l18571_b1319dbbb2_8.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l18563_286ccf319c_0.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = local_t2p_l18564_c8d9bb80b4_1.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = local_t2p_l18565_dadc12a511_2.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = local_t2p_l18566_e0ec4b25ee_3.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = local_t2p_l18567_803e548a5e_4.get()
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = local_t2p_l18568_fa83188864_5.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l18569_7ba0cd5594_6.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = local_t2p_l18570_d8d447dfad_7.get()
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        def value_74(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                            def invoke(argument8):
                                return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                            def clone():
                                value_75 = capture0.get()
                                value_76 = _storage._copy_37f69ecb266d05(value_75, True)
                                value_77 = _Cell(value_76)
                                value_78 = capture1.get()
                                value_79 = _Cell(value_78)
                                value_80 = capture2.get()
                                value_81 = _Cell(value_80)
                                value_82 = capture3.get()
                                value_83 = _Cell(value_82)
                                value_84 = capture4.get()
                                value_85 = _Cell(value_84)
                                value_86 = capture5.get()
                                value_87 = _Cell(value_86)
                                value_88 = capture6.get()
                                value_89 = _Cell(value_88)
                                value_90 = capture7.get()
                                value_91 = _Cell(value_90)
                                return value_74(value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91)
                            return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__f7a1f55465), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                        value_92 = _roots.keep(value_74(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73))
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_56, value_93)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca = False
def fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca(state, local_t2p_l18695_8a4a221c81_0, local_t2p_l18696_90b853ac28_1, local_t2p_l18697_8e4e92f31f_2, local_t2p_l18698_d069e41097_3, local_t2p_l18699_b54661d637_4, local_t2p_l18700_cf091643c3_5, local_t2p_l18701_9564d59f64_6, local_t2p_l18702_71ca525a50_7, local_t2p_l18703_09dcb34928_8) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca, unit_a28d0c353178, unit_bb8e3355b0d6
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_4 as unit_bb8e3355b0d6
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__d24f4434ca = True
    with state._heap.frame(state, (local_t2p_l18695_8a4a221c81_0, local_t2p_l18696_90b853ac28_1, local_t2p_l18697_8e4e92f31f_2, local_t2p_l18698_d069e41097_3, local_t2p_l18699_b54661d637_4, local_t2p_l18700_cf091643c3_5, local_t2p_l18701_9564d59f64_6, local_t2p_l18702_71ca525a50_7, local_t2p_l18703_09dcb34928_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l18703_09dcb34928_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("current_4939")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("current")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(False)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_11, value_12, value_13, value_14)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l18703_09dcb34928_8.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l18695_8a4a221c81_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l18696_90b853ac28_1.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l18697_8e4e92f31f_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l18698_d069e41097_3.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l18699_b54661d637_4.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l18700_cf091643c3_5.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l18701_9564d59f64_6.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l18702_71ca525a50_7.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                def value_35(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__468efbd636(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _storage._copy_37f69ecb266d05(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture1.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture3.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture4.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture5.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture6.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture7.get()
                        value_52 = _Cell(value_51)
                        return value_35(value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52)
                    return _Function(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__468efbd636, invoke, clone, state._function_code(unit_bb8e3355b0d6.fn_apps_desktop_src_client_WelcomePage_tsx__468efbd636), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_53 = _roots.keep(value_35(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34))
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_17, value_54)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6(state, local_t2p_l18944_28b400373c_0, local_t2p_l18945_deb9b64e2c_1, local_t2p_l18946_1fd52430b8_2, local_t2p_l18947_5ec19b5dff_3, local_t2p_l18948_794085fa28_4, local_t2p_l18949_4c19fd2b33_5) -> None:
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6, unit_740b8e740103, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__9113a3cae6 = True
    with state._heap.frame(state, (local_t2p_l18944_28b400373c_0, local_t2p_l18945_deb9b64e2c_1, local_t2p_l18946_1fd52430b8_2, local_t2p_l18947_5ec19b5dff_3, local_t2p_l18948_794085fa28_4, local_t2p_l18949_4c19fd2b33_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l18949_4c19fd2b33_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_10)
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l18949_4c19fd2b33_5.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l18944_28b400373c_0.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l18945_deb9b64e2c_1.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l18946_1fd52430b8_2.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l18947_5ec19b5dff_3.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l18948_794085fa28_4.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        def value_25(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _storage._copy_37f69ecb266d05(value_26, True)
                                value_28 = _Cell(value_27)
                                value_29 = capture1.get()
                                value_30 = _Cell(value_29)
                                value_31 = capture2.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture3.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture4.get()
                                value_36 = _Cell(value_35)
                                return value_25(value_28, value_30, value_32, value_34, value_36)
                            return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__5a685066f6), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_38)
                else:
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l18949_4c19fd2b33_5.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l18944_28b400373c_0.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = local_t2p_l18945_deb9b64e2c_1.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = local_t2p_l18946_1fd52430b8_2.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = local_t2p_l18947_5ec19b5dff_3.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = local_t2p_l18948_794085fa28_4.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        def value_53(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_54 = capture0.get()
                                value_55 = _storage._copy_37f69ecb266d05(value_54, True)
                                value_56 = _Cell(value_55)
                                value_57 = capture1.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture2.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture3.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture4.get()
                                value_64 = _Cell(value_63)
                                return value_53(value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429, invoke, clone, state._function_code(unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__87a9257429), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_65 = _roots.keep(value_53(value_44, value_46, value_48, value_50, value_52))
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_41, value_66)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b620d450b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__0b620d450b(state, local_t2p_l19144_14d5d6a789_0, local_t2p_l19145_d24af9c555_1, local_t2p_l19146_1a108a6d84_2, local_t2p_l19147_5f1cb6adb2_3, local_t2p_l19148_00a77ad34a_4, local_t2p_l19149_3c4c8c9775_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__0b620d450b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b620d450b, unit_6e84211e0868
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b620d450b:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_0 as unit_6e84211e0868
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__0b620d450b = True
    with state._heap.frame(state, (local_t2p_l19144_14d5d6a789_0, local_t2p_l19145_d24af9c555_1, local_t2p_l19146_1a108a6d84_2, local_t2p_l19147_5f1cb6adb2_3, local_t2p_l19148_00a77ad34a_4, local_t2p_l19149_3c4c8c9775_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19144_14d5d6a789_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l19145_d24af9c555_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l19149_3c4c8c9775_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19146_1a108a6d84_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19147_5f1cb6adb2_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_6e84211e0868.fn_apps_desktop_src_client_WelcomePage_tsx__c623a6d1b7(state, value_8, value_10, value_12, value_15, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__95d799810b = False
def fn_apps_desktop_src_client_WelcomePage_tsx__95d799810b(state, local_t2p_l19248_ea5bbfdc10_0, local_t2p_l19249_43cffac1f2_1, local_t2p_l19250_31130983bb_2, local_t2p_l19251_0c8e813c03_3, local_t2p_l19252_7df504744f_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__95d799810b"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__95d799810b, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_967f0af1c07f, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d24b0268cb07, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__95d799810b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_c as unit_967f0af1c07f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_1 as unit_d24b0268cb07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__95d799810b = True
    with state._heap.frame(state, (local_t2p_l19248_ea5bbfdc10_0, local_t2p_l19249_43cffac1f2_1, local_t2p_l19250_31130983bb_2, local_t2p_l19251_0c8e813c03_3, local_t2p_l19252_7df504744f_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("timer")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l19253_280811bb1f_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l19249_43cffac1f2_1.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = "copied"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_14,))
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_13, value_16)
                        value_18 = _roots.keep(not (value_17))
                        value_19 = value_18
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_19,))
                        _roots.operands[-1].append(value_20)
                        local_t2p_l19254_633e11ea36_20 = _roots.bind(_Cell(value_20))
                    value_22 = local_t2p_l19254_633e11ea36_20.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                    _roots.operands[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_24)
                    if value_25:
                        value_27 = local_t2p_l19249_43cffac1f2_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = "failed"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_30, value_33)
                        value_35 = _roots.keep(not (value_34))
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_36,))
                        _roots.operands[-1].append(value_37)
                        value_26 = value_37
                    else:
                        value_38 = local_t2p_l19254_633e11ea36_20.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_26 = value_39
                    value_40 = _roots.keep(value_26)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_41)
                if value_42:
                    try:
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_43)
                        return value_43
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l19253_280811bb1f_8.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell("setTimeout")
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(True)
                _roots.operands[-1].append(value_47)
                value_48 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_46, value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_52 = _Cell("")
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(0.0)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell("")
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(False)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(True)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l19248_ea5bbfdc10_0.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        def value_59(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _Cell(value_60)
                                return value_59(value_61)
                            return _Function(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0, invoke, clone, state._function_code(unit_d24b0268cb07.fn_apps_desktop_src_client_WelcomePage_tsx__2214917ad0), (state, capture0,))
                        value_62 = _roots.keep(value_59(value_58))
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_52, value_53, value_54, value_55, value_56, value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = 2000.0
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_66,))
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = _roots.keep(_Vector([value_65, value_68], 2))
                        local_t2p_l19255_2091d05998_69 = _roots.bind(_Cell(value_69))
                    value_71 = _roots.keep(local_t2p_l19255_2091d05998_69)
                    value_72 = _roots.keep(value_71)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell("setTimeout")
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(True)
                _roots.operands[-1].append(value_75)
                value_76 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_49, value_51, value_73, value_74, value_75)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_45, value_77)
            with _roots.heap.statement_context:
                value_79 = _Cell("")
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(0.0)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell("")
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(False)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(True)
                _roots.operands[-1].append(value_83)
                value_84 = local_t2p_l19253_280811bb1f_8.get()
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                def value_86(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        return value_86(value_88)
                    return _Function(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e, invoke, clone, state._function_code(unit_967f0af1c07f.fn_apps_desktop_src_client_WelcomePage_tsx__f1ebfc305e), (state, capture0,))
                value_89 = _roots.keep(value_86(value_85))
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_79, value_80, value_81, value_82, value_83, value_90)
                _roots.operands[-1].append(value_91)
                _roots.operands[0].append(value_91)
                return value_91
            try:
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_92)
                return value_92
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__f6ec75bca2 = False
def fn_apps_desktop_src_client_WelcomePage_tsx__f6ec75bca2(state, local_t2p_l19291_1fd96f712f_0, local_t2p_l19292_da4d913e77_1, local_t2p_l19293_36ab5a0e52_2, local_t2p_l19294_d59a9627ba_3, local_t2p_l19295_b1d5c4c66e_4, local_t2p_l19296_70ed79b2ed_5):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__f6ec75bca2"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f6ec75bca2, unit_433b077bddaa, unit_978244ecfe9e
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f6ec75bca2:
        from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_a as unit_433b077bddaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__f6ec75bca2 = True
    with state._heap.frame(state, (local_t2p_l19291_1fd96f712f_0, local_t2p_l19292_da4d913e77_1, local_t2p_l19293_36ab5a0e52_2, local_t2p_l19294_d59a9627ba_3, local_t2p_l19295_b1d5c4c66e_4, local_t2p_l19296_70ed79b2ed_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19291_1fd96f712f_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l19292_da4d913e77_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l19296_70ed79b2ed_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19293_36ab5a0e52_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19294_d59a9627ba_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l19296_70ed79b2ed_5.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_433b077bddaa.fn_apps_desktop_src_client_WelcomePage_tsx__910751ea42(state, value_8, value_10, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn_apps_desktop_src_client_WelcomePage_tsx__c142f2832e = False
def fn_apps_desktop_src_client_WelcomePage_tsx__c142f2832e(state, local_t2p_l19351_8086702d48_0, local_t2p_l19352_d3644ba0e0_1, local_t2p_l19353_86fa12bfcb_2, local_t2p_l19354_59893d255e_3, local_t2p_l19355_b47905b474_4):
    "Generated function: fn_apps_desktop_src_client_WelcomePage_tsx__c142f2832e"
    global _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c142f2832e, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c142f2832e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_apps_desktop_src_client_WelcomePage_tsx__c142f2832e = True
    with state._heap.frame(state, (local_t2p_l19351_8086702d48_0, local_t2p_l19352_d3644ba0e0_1, local_t2p_l19353_86fa12bfcb_2, local_t2p_l19354_59893d255e_3, local_t2p_l19355_b47905b474_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = local_t2p_l19351_8086702d48_0.get()
                                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                                local_t2p_l19356_dec434870d_7 = _roots.bind(_Cell(value_7))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_9 = local_t2p_l19356_dec434870d_7.get()
                                _roots.operands[-1].append(value_9)
                                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = "analytics"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                                _roots.operands[-1].append(value_15)
                                local_t2p_l19357_8fe04c3625_15 = _roots.bind(_Cell(value_15))
                            with _roots.heap.statement_context:
                                value_17 = local_t2p_l19356_dec434870d_7.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = local_t2p_l19357_8fe04c3625_15.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                                _roots.operands[-1].append(value_23)
                                local_t2p_l19358_65be2e06c6_23 = _roots.bind(_Cell(value_23))
                            value_25 = local_t2p_l19358_65be2e06c6_23.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                            value_27 = value_26 == 0
                            value_28 = value_27
                            if not value_27:
                                value_29 = local_t2p_l19358_65be2e06c6_23.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _storage._read_tag_37f69ecb266d05(value_29, _roots.operands[-1])
                                value_31 = value_30 == 1
                                value_28 = value_31
                            if value_28:
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_33)
                                value_32 = value_33
                            else:
                                value_34 = local_t2p_l19358_65be2e06c6_23.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l19356_dec434870d_7.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = local_t2p_l19357_8fe04c3625_15.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                _roots.operands[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_43 = "auth_page_click"
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_43,))
                                        _roots.operands[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _roots.operands[-1].append(value_45)
                                        def value_46():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                    _roots.operands[-1].append(value_47)
                                                    local_t2p_l19359_044015cd67_47 = _roots.bind(_Cell(value_47))
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l19359_044015cd67_47.get()
                                                    _roots.operands[-1].append(value_49)
                                                    value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                                                    _roots.operands[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _roots.operands[-1].append(value_51)
                                                    value_52 = _Cell("button_name")
                                                    _roots.operands[-1].append(value_52)
                                                    value_53 = "sign_in"
                                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_53,))
                                                    _roots.operands[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _roots.operands[-1].append(value_55)
                                                    value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_51, value_52, value_55)
                                                value_57 = local_t2p_l19359_044015cd67_47.get()
                                                _roots.operands[-1].append(value_57)
                                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                                _roots.operands[-1].append(value_58)
                                                value_59 = _roots.keep(value_58)
                                            return value_59
                                        value_60 = _roots.keep(value_46())
                                        value_61 = _Cell(value_60)
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _roots.keep(_Vector([value_45, value_61], 2))
                                        local_t2p_l19360_b14d1cbede_62 = _roots.bind(_Cell(value_62))
                                    value_64 = _roots.keep(local_t2p_l19360_b14d1cbede_62)
                                    value_65 = _roots.keep(value_64)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_36, value_39, value_42, value_66)
                                _roots.operands[-1].append(value_67)
                                value_32 = value_67
                            value_68 = _roots.keep(value_32)
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_69)
                    value_70 = _roots.keep(value_69)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_71 = local_t2p_l19352_d3644ba0e0_1.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        with _roots.heap.scope_context:
                            try:
                                value_77 = _Vector([], 0)
                                local_t2p_l19361_0257b68145_77 = _roots.bind(_Cell(value_77))
                            finally:
                                _roots.heap.poll()
                            value_79 = _roots.keep(local_t2p_l19361_0257b68145_77)
                            value_80 = _roots.keep(value_79)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell("start")
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(True)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_74, value_76, value_81, value_82, value_83)
                        _roots.operands[-1].append(value_84)
                    value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_85)
                    value_86 = _roots.keep(value_85)
            try:
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_87)
                return value_87
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
