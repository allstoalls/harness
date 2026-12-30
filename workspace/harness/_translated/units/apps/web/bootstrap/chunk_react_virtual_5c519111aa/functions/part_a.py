# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_fn_1021____70595ea25b = False
def fn_chunk_react_virtual_mjs_t2p_fn_1021____70595ea25b(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3, local_t2p_l83_8862fa430a_4, local_t2p_l84_b80febd6a6_5, local_t2p_l85_d19e62c43f_6, local_t2p_l86_e42fdd540d_7, local_t2p_l87_b8501ed3b0_8, local_t2p_l88_53a4f681e3_9, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1021____70595ea25b"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
        local_t2p_l81_ac80d6242e_2 = local_t2p_l81_ac80d6242e_2._value if not local_t2p_l81_ac80d6242e_2._state else local_t2p_l81_ac80d6242e_2.get()
        local_t2p_l82_620cd159b2_3 = local_t2p_l82_620cd159b2_3._value if not local_t2p_l82_620cd159b2_3._state else local_t2p_l82_620cd159b2_3.get()
        local_t2p_l83_8862fa430a_4 = local_t2p_l83_8862fa430a_4._value if not local_t2p_l83_8862fa430a_4._state else local_t2p_l83_8862fa430a_4.get()
        local_t2p_l84_b80febd6a6_5 = local_t2p_l84_b80febd6a6_5._value if not local_t2p_l84_b80febd6a6_5._state else local_t2p_l84_b80febd6a6_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1021____70595ea25b, unit_4b904c3060f4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1021____70595ea25b:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1021____70595ea25b = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "newDeps", False, True)
        local_t2p_l89_8ab40717a2_11 = value_11
        value_13 = local_t2p_l89_8ab40717a2_11
        value_14 = local_t2p_l79_e582939d8a_0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = _Vector([], 0)
        local_t2p_l90_7eadb0def4_16 = _Cell(value_16)
        value_18 = local_t2p_l90_7eadb0def4_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_19, "getDeps", True, True)
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_20, True)
        value_22 = local_t2p_l89_8ab40717a2_11
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "length", True)
        value_25 = local_t2p_l82_620cd159b2_3
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "length", True)
        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_27, True)
        value_29 = not (value_28)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        local_t2p_l91_73f9084c56_31 = value_31
        value_33 = local_t2p_l91_73f9084c56_31
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_36 = local_t2p_l91_73f9084c56_31
            value_35 = value_36
        else:
            value_37 = local_t2p_l89_8ab40717a2_11
            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
            local_t2p_l92_887e886a3b_38 = value_38
            value_40 = local_t2p_l92_887e886a3b_38
            value_41 = "some"
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
            value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
            local_t2p_l93_bae8f70828_43 = value_43
            value_45 = local_t2p_l92_887e886a3b_38
            value_46 = local_t2p_l93_bae8f70828_43
            value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
            local_t2p_l94_457d2acd90_47 = value_47
            value_49 = local_t2p_l94_457d2acd90_47
            value_50 = local_t2p_l92_887e886a3b_38
            value_51 = local_t2p_l93_bae8f70828_43
            value_52 = local_t2p_l82_620cd159b2_3
            value_53 = _Cell(value_52)
            def value_54(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_55 = capture0._value if not capture0._state else capture0.get()
                    value_56 = _Cell(value_55)
                    return value_54(value_56)
                return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e), (state, capture0,))
            value_57 = value_54(value_53)
            value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(dep,index)=>deps[index]!==dep", False, True, value_57, True)
            value_59 = _Cell(value_58)
            value_60 = _Vector([value_59], 1)
            local_t2p_l95_83189293b8_60 = _Cell(value_60)
            value_62 = local_t2p_l95_83189293b8_60
            value_63 = value_62
            value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_63, True)
            value_65 = value_64
            value_35 = value_65
        value_66 = value_35
        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66, True)
        value_68 = not (value_67)
        value_69 = value_68
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
        if value_71:
            value_72 = local_t2p_l83_8862fa430a_4
            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
            return value_73
        else:
            pass
        value_74 = local_t2p_l89_8ab40717a2_11
        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
        local_t2p_l96_15cb31a92e_75 = value_75
        value_77 = local_t2p_l82_620cd159b2_3
        value_78 = local_t2p_l96_15cb31a92e_75
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_77, value_78, True)
        value_80 = local_t2p_l96_15cb31a92e_75
        value_81 = value_80
        value_82 = value_81
        value_83 = local_t2p_l80_57d75c6e32_1
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_85 = _Vector([], 0)
        local_t2p_l97_710aa6b62f_85 = _Cell(value_85)
        value_87 = local_t2p_l97_710aa6b62f_85
        value_88 = local_t2p_l89_8ab40717a2_11
        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88, True)
        value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_87, value_89, True)
        value_91 = local_t2p_l97_710aa6b62f_85
        value_92 = value_91
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_83, value_84, value_92, "fn", True, True)
        local_t2p_l98_fb80d8a83a_93 = value_93
        value_95 = local_t2p_l83_8862fa430a_4
        value_96 = local_t2p_l98_fb80d8a83a_93
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_95, value_96, True)
        value_98 = local_t2p_l98_fb80d8a83a_93
        value_99 = value_98
        value_100 = value_99
        value_101 = local_t2p_l81_ac80d6242e_2
        value_102 = _Cell(value_101)
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_104 = _Cell(value_103)
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_102, value_104)
        value_106 = value_105
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
        if value_108:
            value_110 = 0.0
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_110,))
            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_113 = value_112
            value_109 = value_113
        else:
            value_114 = local_t2p_l81_ac80d6242e_2
            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "onChange", True)
            value_109 = value_115
        local_t2p_l99_92f082e013_115 = value_109
        value_117 = local_t2p_l99_92f082e013_115
        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_117, True)
        if value_118:
            value_120 = local_t2p_l84_b80febd6a6_5
            value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
            local_t2p_l100_b145b592de_121 = value_121
            value_123 = local_t2p_l100_b145b592de_121
            value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_123, True)
            if value_124:
                value_126 = local_t2p_l81_ac80d6242e_2
                value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_126, "skipInitialOnChange", True)
                value_125 = value_127
            else:
                value_128 = local_t2p_l100_b145b592de_121
                value_125 = value_128
            value_129 = value_125
            value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_129, True)
            value_131 = not (value_130)
            value_132 = value_131
            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
            value_119 = value_133
        else:
            value_134 = local_t2p_l99_92f082e013_115
            value_119 = value_134
        value_135 = value_119
        value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_135, True)
        if value_136:
            value_137 = local_t2p_l81_ac80d6242e_2
            local_t2p_l101_11840e347f_137 = value_137
            value_139 = local_t2p_l101_11840e347f_137
            value_140 = "onChange"
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
            value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_139, value_141, True)
            local_t2p_l102_cfdbf1cea5_142 = value_142
            value_144 = local_t2p_l101_11840e347f_137
            value_145 = local_t2p_l102_cfdbf1cea5_142
            value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_144, value_145, True)
            local_t2p_l103_c6600a5705_146 = value_146
            value_148 = local_t2p_l103_c6600a5705_146
            value_149 = local_t2p_l101_11840e347f_137
            value_150 = local_t2p_l102_cfdbf1cea5_142
            value_151 = local_t2p_l83_8862fa430a_4
            value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
            value_153 = _Cell(value_152)
            value_154 = _Vector([value_153], 1)
            local_t2p_l104_7e36effbcb_154 = _Cell(value_154)
            value_156 = local_t2p_l104_7e36effbcb_154
            value_157 = value_156
            value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_148, value_149, value_150, value_157, True)
            value_159 = value_158
        else:
            pass
        value_160 = False
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_160,))
        local_t2p_l105_94afa48e74_161 = value_161
        value_163 = local_t2p_l84_b80febd6a6_5
        value_164 = local_t2p_l105_94afa48e74_161
        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_163, value_164, True)
        value_166 = local_t2p_l105_94afa48e74_161
        value_167 = value_166
        value_168 = value_167
        value_169 = local_t2p_l83_8862fa430a_4
        value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169, True)
        return value_170
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_171
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35162____8f81011539 = False
def fn_chunk_react_virtual_mjs_t2p_fn_35162____8f81011539(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35162____8f81011539"
    if not _by_value:
        local_t2p_l461_2459c399db_0 = local_t2p_l461_2459c399db_0._value if not local_t2p_l461_2459c399db_0._state else local_t2p_l461_2459c399db_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35162____8f81011539, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35162____8f81011539:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35162____8f81011539 = True
    try:
        value_5 = local_t2p_l461_2459c399db_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        local_t2p_l465_674f3ec0aa_6 = value_6
        value_8 = local_t2p_l465_674f3ec0aa_6
        value_9 = "_didMount"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l466_b2a921a891_11 = value_11
        value_13 = local_t2p_l465_674f3ec0aa_6
        value_14 = local_t2p_l466_b2a921a891_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l467_77efe3b9a4_15 = value_15
        value_17 = local_t2p_l467_77efe3b9a4_15
        value_18 = local_t2p_l465_674f3ec0aa_6
        value_19 = local_t2p_l466_b2a921a891_11
        value_20 = _Vector([], 0)
        local_t2p_l468_2160f67ed6_20 = _Cell(value_20)
        value_22 = local_t2p_l468_2160f67ed6_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2184____a9154b4d83 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2184____a9154b4d83(state, local_t2p_l725_4c74794d5e_0, local_t2p_l726_e7c44aaf9c_1, local_t2p_l727_e2574c6b2b_2, local_t2p_l728_caa1846780_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2184____a9154b4d83"
    if not _by_value:
        local_t2p_l725_4c74794d5e_0 = local_t2p_l725_4c74794d5e_0._value if not local_t2p_l725_4c74794d5e_0._state else local_t2p_l725_4c74794d5e_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2184____a9154b4d83, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2184____a9154b4d83:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2184____a9154b4d83 = True
    try:
        value_5 = 0.0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = value_7
        local_t2p_l729_b24802e782_8 = value_8
        value_10 = local_t2p_l725_4c74794d5e_0
        value_11 = local_t2p_l729_b24802e782_8
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_10, value_11, True)
        value_13 = local_t2p_l729_b24802e782_8
        value_14 = value_13
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d = False
def fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d(state, local_t2p_l751_0ff01b33b6_0, local_t2p_l752_f592c34038_1, local_t2p_l753_373fe7cb50_2, local_t2p_l754_13cbea76dc_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d"
    if not _by_value:
        local_t2p_l751_0ff01b33b6_0 = local_t2p_l751_0ff01b33b6_0._value if not local_t2p_l751_0ff01b33b6_0._state else local_t2p_l751_0ff01b33b6_0.get()
        local_t2p_l752_f592c34038_1 = local_t2p_l752_f592c34038_1._value if not local_t2p_l752_f592c34038_1._state else local_t2p_l752_f592c34038_1.get()
        local_t2p_l754_13cbea76dc_3 = local_t2p_l754_13cbea76dc_3._value if not local_t2p_l754_13cbea76dc_3._state else local_t2p_l754_13cbea76dc_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d, unit_408a44ecdc23, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d = True
    try:
        value_5 = local_t2p_l754_13cbea76dc_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l751_0ff01b33b6_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l752_f592c34038_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l754_13cbea76dc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_fn_2347____22cdc8a179(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_3530____abec969b29 = False
def fn_chunk_react_virtual_mjs_t2p_fn_3530____abec969b29(state, local_t2p_l889_49782b2e23_0, local_t2p_l890_81eec5714b_1, local_t2p_l891_d1382abcb2_2, local_t2p_l892_9fa616feda_3, local_t2p_l893_e4f1de5e53_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_3530____abec969b29"
    if not _by_value:
        local_t2p_l889_49782b2e23_0 = local_t2p_l889_49782b2e23_0._value if not local_t2p_l889_49782b2e23_0._state else local_t2p_l889_49782b2e23_0.get()
        local_t2p_l890_81eec5714b_1 = local_t2p_l890_81eec5714b_1._value if not local_t2p_l890_81eec5714b_1._state else local_t2p_l890_81eec5714b_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_3530____abec969b29, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_3530____abec969b29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_3530____abec969b29 = True
    try:
        value_6 = local_t2p_l889_49782b2e23_0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l894_2801a66eb1_8 = value_8
        value_10 = local_t2p_l894_2801a66eb1_8
        value_11 = local_t2p_l890_81eec5714b_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "innerWidth", True)
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "width", value_13, True)
        value_15 = local_t2p_l894_2801a66eb1_8
        value_16 = local_t2p_l890_81eec5714b_1
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "innerHeight", True)
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, "height", value_18, True)
        value_20 = local_t2p_l894_2801a66eb1_8
        value_21 = value_20
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l895_a5e669fba9_23 = _Cell(value_23)
        value_25 = local_t2p_l895_a5e669fba9_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_26, "cb", True, True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_28
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_react_virtual_mjs_t2p_call_3530____a7d10d1ec9(state, local_t2p_l896_cb333022e9_0, local_t2p_l897_3dd52b6d85_1, local_t2p_l898_3a443874b5_2, local_t2p_l899_4fde799f57_3, local_t2p_l900_89fe1ccc52_4, local_t2p_l901_5009d65922_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_3530____a7d10d1ec9"
    if not _by_value:
        local_t2p_l896_cb333022e9_0 = local_t2p_l896_cb333022e9_0._value if not local_t2p_l896_cb333022e9_0._state else local_t2p_l896_cb333022e9_0.get()
        local_t2p_l897_3dd52b6d85_1 = local_t2p_l897_3dd52b6d85_1._value if not local_t2p_l897_3dd52b6d85_1._state else local_t2p_l897_3dd52b6d85_1.get()
        local_t2p_l898_3a443874b5_2 = local_t2p_l898_3a443874b5_2._value if not local_t2p_l898_3a443874b5_2._state else local_t2p_l898_3a443874b5_2.get()
        local_t2p_l899_4fde799f57_3 = local_t2p_l899_4fde799f57_3._value if not local_t2p_l899_4fde799f57_3._state else local_t2p_l899_4fde799f57_3.get()
        local_t2p_l901_5009d65922_5 = local_t2p_l901_5009d65922_5._value if not local_t2p_l901_5009d65922_5._state else local_t2p_l901_5009d65922_5.get()
    try:
        value_7 = local_t2p_l896_cb333022e9_0
        value_8 = local_t2p_l897_3dd52b6d85_1
        value_9 = local_t2p_l901_5009d65922_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l898_3a443874b5_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l899_4fde799f57_3
        value_14 = _Cell(value_13)
        value_15 = fn_chunk_react_virtual_mjs_t2p_fn_3530____abec969b29(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f = False
def fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f(state, local_t2p_l911_219720eed0_0, local_t2p_l912_0f23a44815_1, local_t2p_l913_fad8ad5d81_2, local_t2p_l914_cc39e8f058_3, local_t2p_l915_8f4ac80bf9_4, local_t2p_l916_39a91f0ae6_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f"
    if not _by_value:
        local_t2p_l911_219720eed0_0 = local_t2p_l911_219720eed0_0._value if not local_t2p_l911_219720eed0_0._state else local_t2p_l911_219720eed0_0.get()
        local_t2p_l912_0f23a44815_1 = local_t2p_l912_0f23a44815_1._value if not local_t2p_l912_0f23a44815_1._state else local_t2p_l912_0f23a44815_1.get()
        local_t2p_l913_fad8ad5d81_2 = local_t2p_l913_fad8ad5d81_2._value if not local_t2p_l913_fad8ad5d81_2._state else local_t2p_l913_fad8ad5d81_2.get()
        local_t2p_l914_cc39e8f058_3 = local_t2p_l914_cc39e8f058_3._value if not local_t2p_l914_cc39e8f058_3._state else local_t2p_l914_cc39e8f058_3.get()
        local_t2p_l916_39a91f0ae6_5 = local_t2p_l916_39a91f0ae6_5._value if not local_t2p_l916_39a91f0ae6_5._state else local_t2p_l916_39a91f0ae6_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_3677____16ae5b386f = True
    try:
        value_7 = local_t2p_l911_219720eed0_0
        value_8 = local_t2p_l912_0f23a44815_1
        value_9 = local_t2p_l916_39a91f0ae6_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l913_fad8ad5d81_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l914_cc39e8f058_3
        value_14 = _Cell(value_13)
        value_15 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_3677____c6d55534a5(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be = False
def fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be(state, local_t2p_l1600_5e2900c696_0, local_t2p_l1601_90253dd017_1, local_t2p_l1602_96c3d7e989_2, local_t2p_l1603_f1dcd035a8_3, local_t2p_l1604_f70011fe1b_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be"
    if not _by_value:
        local_t2p_l1600_5e2900c696_0 = local_t2p_l1600_5e2900c696_0._value if not local_t2p_l1600_5e2900c696_0._state else local_t2p_l1600_5e2900c696_0.get()
        local_t2p_l1601_90253dd017_1 = local_t2p_l1601_90253dd017_1._value if not local_t2p_l1601_90253dd017_1._state else local_t2p_l1601_90253dd017_1.get()
        local_t2p_l1602_96c3d7e989_2 = local_t2p_l1602_96c3d7e989_2._value if not local_t2p_l1602_96c3d7e989_2._state else local_t2p_l1602_96c3d7e989_2.get()
        local_t2p_l1604_f70011fe1b_4 = local_t2p_l1604_f70011fe1b_4._value if not local_t2p_l1604_f70011fe1b_4._state else local_t2p_l1604_f70011fe1b_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_8054____7accc5d4be = True
    try:
        value_6 = local_t2p_l1600_5e2900c696_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1604_f70011fe1b_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1601_90253dd017_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1602_96c3d7e989_2
        value_13 = _Cell(value_12)
        value_14 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_8054____c135631bac(state, value_7, value_9, value_11, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00 = False
def fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00(state, local_t2p_l1771_dbf24c329b_0, local_t2p_l1772_72bdba7adb_1, local_t2p_l1773_d2f56b3abe_2, local_t2p_l1774_3bfeff7585_3, local_t2p_l1775_97ccce7152_4, local_t2p_l1776_f2ca7f733e_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00"
    if not _by_value:
        local_t2p_l1771_dbf24c329b_0 = local_t2p_l1771_dbf24c329b_0._value if not local_t2p_l1771_dbf24c329b_0._state else local_t2p_l1771_dbf24c329b_0.get()
        local_t2p_l1772_72bdba7adb_1 = local_t2p_l1772_72bdba7adb_1._value if not local_t2p_l1772_72bdba7adb_1._state else local_t2p_l1772_72bdba7adb_1.get()
        local_t2p_l1773_d2f56b3abe_2 = local_t2p_l1773_d2f56b3abe_2._value if not local_t2p_l1773_d2f56b3abe_2._state else local_t2p_l1773_d2f56b3abe_2.get()
        local_t2p_l1774_3bfeff7585_3 = local_t2p_l1774_3bfeff7585_3._value if not local_t2p_l1774_3bfeff7585_3._state else local_t2p_l1774_3bfeff7585_3.get()
        local_t2p_l1776_f2ca7f733e_5 = local_t2p_l1776_f2ca7f733e_5._value if not local_t2p_l1776_f2ca7f733e_5._state else local_t2p_l1776_f2ca7f733e_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00, unit_51fda80c043a, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00 = True
    try:
        value_7 = local_t2p_l1771_dbf24c329b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1772_72bdba7adb_1
        value_10 = local_t2p_l1776_f2ca7f733e_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1773_d2f56b3abe_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1774_3bfeff7585_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1776_f2ca7f733e_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_10361____705a01f456(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_10462____8ff92ef6eb = False
def fn_chunk_react_virtual_mjs_t2p_fn_10462____8ff92ef6eb(state, local_t2p_l1777_47f7a2cd25_0, local_t2p_l1778_85a84d4ab1_1, local_t2p_l1779_f7c40e9cf6_2, local_t2p_l1780_ea4bdc3f08_3, local_t2p_l1781_1b4cc8ff69_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_10462____8ff92ef6eb"
    if not _by_value:
        local_t2p_l1778_85a84d4ab1_1 = local_t2p_l1778_85a84d4ab1_1._value if not local_t2p_l1778_85a84d4ab1_1._state else local_t2p_l1778_85a84d4ab1_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_10462____8ff92ef6eb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_10462____8ff92ef6eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_10462____8ff92ef6eb = True
    try:
        value_6 = local_t2p_l1778_85a84d4ab1_1
        local_t2p_l1782_c3dc9bbc4e_6 = value_6
        value_8 = local_t2p_l1782_c3dc9bbc4e_6
        value_9 = "calculateRange"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l1783_c846255eaf_11 = value_11
        value_13 = local_t2p_l1782_c3dc9bbc4e_6
        value_14 = local_t2p_l1783_c846255eaf_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1784_efa9f9f464_15 = value_15
        value_17 = local_t2p_l1784_efa9f9f464_15
        value_18 = local_t2p_l1782_c3dc9bbc4e_6
        value_19 = local_t2p_l1783_c846255eaf_11
        value_20 = _Vector([], 0)
        local_t2p_l1785_f7aec42a27_20 = _Cell(value_20)
        value_22 = local_t2p_l1785_f7aec42a27_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = local_t2p_l1778_85a84d4ab1_1
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "isScrolling", True)
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l1778_85a84d4ab1_1
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "range", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_33 = local_t2p_l1778_85a84d4ab1_1
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "range", True)
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "startIndex", True)
            value_32 = value_35
        else:
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_32 = value_36
        value_37 = _Cell(value_32)
        value_38 = local_t2p_l1778_85a84d4ab1_1
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "range", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        if value_40:
            value_42 = local_t2p_l1778_85a84d4ab1_1
            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "range", True)
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "endIndex", True)
            value_41 = value_44
        else:
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_41 = value_45
        value_46 = _Cell(value_41)
        value_47 = _Vector([value_28, value_37, value_46], 3)
        local_t2p_l1786_18075c2c29_47 = _Cell(value_47)
        value_49 = local_t2p_l1786_18075c2c29_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_50, True)
        return value_51
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_10789____19db22a007 = False
def fn_chunk_react_virtual_mjs_t2p_fn_10789____19db22a007(state, local_t2p_l1831_e26e602319_0, local_t2p_l1832_71b22adde8_1, local_t2p_l1833_9d67f16946_2, local_t2p_l1834_3aa752bfd6_3, local_t2p_l1835_90b486be38_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_10789____19db22a007"
    if not _by_value:
        local_t2p_l1831_e26e602319_0 = local_t2p_l1831_e26e602319_0._value if not local_t2p_l1831_e26e602319_0._state else local_t2p_l1831_e26e602319_0.get()
        local_t2p_l1832_71b22adde8_1 = local_t2p_l1832_71b22adde8_1._value if not local_t2p_l1832_71b22adde8_1._state else local_t2p_l1832_71b22adde8_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_10789____19db22a007, unit_4d89f1d7a209, unit_4e31027b0653, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_10789____19db22a007:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_10789____19db22a007 = True
    try:
        value_6 = local_t2p_l1832_71b22adde8_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "unsubs", True)
        local_t2p_l1836_728bf8f32b_7 = value_7
        value_9 = local_t2p_l1836_728bf8f32b_7
        value_10 = "filter"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l1837_6226aaa3da_12 = value_12
        value_14 = local_t2p_l1836_728bf8f32b_7
        value_15 = local_t2p_l1837_6226aaa3da_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l1838_93c4bf17fb_16 = value_16
        value_18 = local_t2p_l1838_93c4bf17fb_16
        value_19 = local_t2p_l1836_728bf8f32b_7
        value_20 = local_t2p_l1837_6226aaa3da_12
        value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Boolean", True, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l1839_d5e07013e0_23 = _Cell(value_23)
        value_25 = local_t2p_l1839_d5e07013e0_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        local_t2p_l1840_519ddbc968_28 = value_28
        value_30 = local_t2p_l1840_519ddbc968_28
        value_31 = "forEach"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l1841_37671b7c6f_33 = value_33
        value_35 = local_t2p_l1840_519ddbc968_28
        value_36 = local_t2p_l1841_37671b7c6f_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l1842_ea6b8f385e_37 = value_37
        value_39 = local_t2p_l1842_ea6b8f385e_37
        value_40 = local_t2p_l1840_519ddbc968_28
        value_41 = local_t2p_l1841_37671b7c6f_33
        value_42 = local_t2p_l1831_e26e602319_0
        value_43 = _Cell(value_42)
        def value_44(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _Cell(value_45)
                return value_44(value_46)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c), (state, capture0,))
        value_47 = value_44(value_43)
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "d=>d()", False, True, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l1843_a2928fea3d_50 = _Cell(value_50)
        value_52 = local_t2p_l1843_a2928fea3d_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_53, True)
        value_55 = value_54
        value_56 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1844_94b0f3c920_56 = value_56
        value_58 = "unsubs"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        local_t2p_l1845_fb27d92f6e_59 = value_59
        value_61 = _Vector([], 0)
        local_t2p_l1846_c34a4e86d0_61 = _Cell(value_61)
        value_63 = local_t2p_l1846_c34a4e86d0_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_64, True)
        local_t2p_l1847_695a0eb042_65 = value_65
        value_67 = local_t2p_l1844_94b0f3c920_56
        value_68 = local_t2p_l1845_fb27d92f6e_59
        value_69 = local_t2p_l1847_695a0eb042_65
        value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_67, value_68, value_69, True, True)
        value_71 = local_t2p_l1847_695a0eb042_65
        value_72 = value_71
        value_73 = value_72
        value_74 = local_t2p_l1832_71b22adde8_1
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "observer", True)
        local_t2p_l1848_9e43fe2c72_75 = value_75
        value_77 = local_t2p_l1848_9e43fe2c72_75
        value_78 = "disconnect"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_77, value_79, True)
        local_t2p_l1849_0bfb7e6490_80 = value_80
        value_82 = local_t2p_l1848_9e43fe2c72_75
        value_83 = local_t2p_l1849_0bfb7e6490_80
        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_82, value_83, True)
        local_t2p_l1850_2aec6ece6e_84 = value_84
        value_86 = local_t2p_l1850_2aec6ece6e_84
        value_87 = local_t2p_l1848_9e43fe2c72_75
        value_88 = local_t2p_l1849_0bfb7e6490_80
        value_89 = _Vector([], 0)
        local_t2p_l1851_a3abf82a2e_89 = _Cell(value_89)
        value_91 = local_t2p_l1851_a3abf82a2e_89
        value_92 = value_91
        value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_86, value_87, value_88, value_92, True)
        value_94 = value_93
        value_95 = local_t2p_l1832_71b22adde8_1
        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "rafId", True)
        value_97 = _Cell(value_96)
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_99 = _Cell(value_98)
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_97, value_99)
        value_101 = not (value_100)
        value_102 = value_101
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
        local_t2p_l1852_16a853ecf2_103 = value_103
        value_105 = local_t2p_l1852_16a853ecf2_103
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
        if value_106:
            value_108 = local_t2p_l1832_71b22adde8_1
            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "targetWindow", True)
            value_107 = value_109
        else:
            value_110 = local_t2p_l1852_16a853ecf2_103
            value_107 = value_110
        value_111 = value_107
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_111, True)
        if value_112:
            value_113 = local_t2p_l1832_71b22adde8_1
            value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_113, "targetWindow", True)
            local_t2p_l1853_8f5ffdd6e7_114 = value_114
            value_116 = local_t2p_l1853_8f5ffdd6e7_114
            value_117 = "cancelAnimationFrame"
            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
            value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_116, value_118, True)
            local_t2p_l1854_9627dafb4c_119 = value_119
            value_121 = local_t2p_l1853_8f5ffdd6e7_114
            value_122 = local_t2p_l1854_9627dafb4c_119
            value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_121, value_122, True)
            local_t2p_l1855_109a78123b_123 = value_123
            value_125 = local_t2p_l1855_109a78123b_123
            value_126 = local_t2p_l1853_8f5ffdd6e7_114
            value_127 = local_t2p_l1854_9627dafb4c_119
            value_128 = local_t2p_l1832_71b22adde8_1
            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_128, "rafId", True)
            value_130 = _Cell(value_129)
            value_131 = _Vector([value_130], 1)
            local_t2p_l1856_7b4f91d086_131 = _Cell(value_131)
            value_133 = local_t2p_l1856_7b4f91d086_131
            value_134 = value_133
            value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_125, value_126, value_127, value_134, True)
            value_136 = value_135
            value_137 = local_t2p_l1832_71b22adde8_1
            local_t2p_l1857_e754516cbe_137 = value_137
            value_139 = "rafId"
            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
            local_t2p_l1858_9f52d502c9_140 = value_140
            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l1859_4515f94886_142 = value_142
            value_144 = local_t2p_l1857_e754516cbe_137
            value_145 = local_t2p_l1858_9f52d502c9_140
            value_146 = local_t2p_l1859_4515f94886_142
            value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_144, value_145, value_146, True, True)
            value_148 = local_t2p_l1859_4515f94886_142
            value_149 = value_148
            value_150 = value_149
        else:
            pass
        value_151 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1860_88df748d5e_151 = value_151
        value_153 = "scrollState"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        local_t2p_l1861_7f3083a11d_154 = value_154
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l1862_6ea945241b_156 = value_156
        value_158 = local_t2p_l1860_88df748d5e_151
        value_159 = local_t2p_l1861_7f3083a11d_154
        value_160 = local_t2p_l1862_6ea945241b_156
        value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_158, value_159, value_160, True, True)
        value_162 = local_t2p_l1862_6ea945241b_156
        value_163 = value_162
        value_164 = value_163
        value_165 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1863_e76151f006_165 = value_165
        value_167 = "isScrolling"
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
        local_t2p_l1864_a067946e3c_168 = value_168
        value_170 = False
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
        local_t2p_l1865_3054ec7dc7_171 = value_171
        value_173 = local_t2p_l1863_e76151f006_165
        value_174 = local_t2p_l1864_a067946e3c_168
        value_175 = local_t2p_l1865_3054ec7dc7_171
        value_176 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_173, value_174, value_175, True, True)
        value_177 = local_t2p_l1865_3054ec7dc7_171
        value_178 = value_177
        value_179 = value_178
        value_180 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1866_e0aae943ee_180 = value_180
        value_182 = "scrollDirection"
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
        local_t2p_l1867_e9ac9d80de_183 = value_183
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l1868_f25c87dba6_185 = value_185
        value_187 = local_t2p_l1866_e0aae943ee_180
        value_188 = local_t2p_l1867_e9ac9d80de_183
        value_189 = local_t2p_l1868_f25c87dba6_185
        value_190 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_187, value_188, value_189, True, True)
        value_191 = local_t2p_l1868_f25c87dba6_185
        value_192 = value_191
        value_193 = value_192
        value_194 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1869_cfd063d77a_194 = value_194
        value_196 = "_iosDeferredAdjustment"
        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
        local_t2p_l1870_dd6130e573_197 = value_197
        value_199 = 0.0
        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_199,))
        local_t2p_l1871_31683406bd_200 = value_200
        value_202 = local_t2p_l1869_cfd063d77a_194
        value_203 = local_t2p_l1870_dd6130e573_197
        value_204 = local_t2p_l1871_31683406bd_200
        value_205 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_202, value_203, value_204, True, True)
        value_206 = local_t2p_l1871_31683406bd_200
        value_207 = value_206
        value_208 = value_207
        value_209 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1872_ea13bd2ce0_209 = value_209
        value_211 = "_iosTouching"
        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
        local_t2p_l1873_5d89422a0c_212 = value_212
        value_214 = False
        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_214,))
        local_t2p_l1874_3c5f62cc84_215 = value_215
        value_217 = local_t2p_l1872_ea13bd2ce0_209
        value_218 = local_t2p_l1873_5d89422a0c_212
        value_219 = local_t2p_l1874_3c5f62cc84_215
        value_220 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_217, value_218, value_219, True, True)
        value_221 = local_t2p_l1874_3c5f62cc84_215
        value_222 = value_221
        value_223 = value_222
        value_224 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1875_b917b22da8_224 = value_224
        value_226 = "_iosJustTouchEnded"
        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
        local_t2p_l1876_600a8ef9d1_227 = value_227
        value_229 = False
        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_229,))
        local_t2p_l1877_7db9bedb31_230 = value_230
        value_232 = local_t2p_l1875_b917b22da8_224
        value_233 = local_t2p_l1876_600a8ef9d1_227
        value_234 = local_t2p_l1877_7db9bedb31_230
        value_235 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_232, value_233, value_234, True, True)
        value_236 = local_t2p_l1877_7db9bedb31_230
        value_237 = value_236
        value_238 = value_237
        value_239 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1878_8fe7fe1461_239 = value_239
        value_241 = "scrollElement"
        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
        local_t2p_l1879_d1454baf46_242 = value_242
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l1880_657ac10569_244 = value_244
        value_246 = local_t2p_l1878_8fe7fe1461_239
        value_247 = local_t2p_l1879_d1454baf46_242
        value_248 = local_t2p_l1880_657ac10569_244
        value_249 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_246, value_247, value_248, True, True)
        value_250 = local_t2p_l1880_657ac10569_244
        value_251 = value_250
        value_252 = value_251
        value_253 = local_t2p_l1832_71b22adde8_1
        local_t2p_l1881_7b0c7ba553_253 = value_253
        value_255 = "targetWindow"
        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
        local_t2p_l1882_24408d83c1_256 = value_256
        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l1883_7eedaf20ca_258 = value_258
        value_260 = local_t2p_l1881_7b0c7ba553_253
        value_261 = local_t2p_l1882_24408d83c1_256
        value_262 = local_t2p_l1883_7eedaf20ca_258
        value_263 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_260, value_261, value_262, True, True)
        value_264 = local_t2p_l1883_7eedaf20ca_258
        value_265 = value_264
        value_266 = value_265
        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_267
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9 = False
def fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9(state, local_t2p_l2101_1e0f983156_0, local_t2p_l2102_2598e014ed_1, local_t2p_l2103_5cfb7cc800_2, local_t2p_l2104_b1b175acc2_3, local_t2p_l2105_801448df85_4, local_t2p_l2106_051697abad_5, local_t2p_l2107_a0cbf44aea_6, local_t2p_l2108_9e66f3446d_7, local_t2p_l2109_5d405c40ec_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9"
    if not _by_value:
        local_t2p_l2101_1e0f983156_0 = local_t2p_l2101_1e0f983156_0._value if not local_t2p_l2101_1e0f983156_0._state else local_t2p_l2101_1e0f983156_0.get()
        local_t2p_l2102_2598e014ed_1 = local_t2p_l2102_2598e014ed_1._value if not local_t2p_l2102_2598e014ed_1._state else local_t2p_l2102_2598e014ed_1.get()
        local_t2p_l2103_5cfb7cc800_2 = local_t2p_l2103_5cfb7cc800_2._value if not local_t2p_l2103_5cfb7cc800_2._state else local_t2p_l2103_5cfb7cc800_2.get()
        local_t2p_l2104_b1b175acc2_3 = local_t2p_l2104_b1b175acc2_3._value if not local_t2p_l2104_b1b175acc2_3._state else local_t2p_l2104_b1b175acc2_3.get()
        local_t2p_l2105_801448df85_4 = local_t2p_l2105_801448df85_4._value if not local_t2p_l2105_801448df85_4._state else local_t2p_l2105_801448df85_4.get()
        local_t2p_l2106_051697abad_5 = local_t2p_l2106_051697abad_5._value if not local_t2p_l2106_051697abad_5._state else local_t2p_l2106_051697abad_5.get()
        local_t2p_l2107_a0cbf44aea_6 = local_t2p_l2107_a0cbf44aea_6._value if not local_t2p_l2107_a0cbf44aea_6._state else local_t2p_l2107_a0cbf44aea_6.get()
        local_t2p_l2109_5d405c40ec_8 = local_t2p_l2109_5d405c40ec_8._value if not local_t2p_l2109_5d405c40ec_8._state else local_t2p_l2109_5d405c40ec_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9, unit_8e3a9c397fa9
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        _linked_fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9 = True
    try:
        value_10 = local_t2p_l2101_1e0f983156_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2102_2598e014ed_1
        value_13 = local_t2p_l2103_5cfb7cc800_2
        value_14 = local_t2p_l2104_b1b175acc2_3
        value_15 = local_t2p_l2105_801448df85_4
        value_16 = local_t2p_l2109_5d405c40ec_8
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l2106_051697abad_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l2107_a0cbf44aea_6
        value_21 = _Cell(value_20)
        value_22 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_fn_13263____4b0c61c7b0(state, value_11, value_12, value_13, value_14, value_15, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_19351____7b13f43e68 = False
def fn_chunk_react_virtual_mjs_t2p_fn_19351____7b13f43e68(state, local_t2p_l2708_7eb380109d_0, local_t2p_l2709_eb56a9f3e5_1, local_t2p_l2710_67b7d7cf94_2, local_t2p_l2711_8a6a3db1e7_3, local_t2p_l2712_173d379e21_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_19351____7b13f43e68"
    if not _by_value:
        local_t2p_l2709_eb56a9f3e5_1 = local_t2p_l2709_eb56a9f3e5_1._value if not local_t2p_l2709_eb56a9f3e5_1._state else local_t2p_l2709_eb56a9f3e5_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_19351____7b13f43e68, unit_a3f5c78ce292
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_19351____7b13f43e68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_19351____7b13f43e68 = True
    try:
        value_6 = local_t2p_l2709_eb56a9f3e5_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "options", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "debug", True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938 = False
def fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938(state, local_t2p_l2739_4a749b00f8_0, local_t2p_l2740_876a097b68_1, local_t2p_l2741_3ccf936f28_2, local_t2p_l2742_38df97f94f_3, local_t2p_l2743_d8c6c99868_4, local_t2p_l2744_9172d369a0_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938"
    if not _by_value:
        local_t2p_l2739_4a749b00f8_0 = local_t2p_l2739_4a749b00f8_0._value if not local_t2p_l2739_4a749b00f8_0._state else local_t2p_l2739_4a749b00f8_0.get()
        local_t2p_l2740_876a097b68_1 = local_t2p_l2740_876a097b68_1._value if not local_t2p_l2740_876a097b68_1._state else local_t2p_l2740_876a097b68_1.get()
        local_t2p_l2741_3ccf936f28_2 = local_t2p_l2741_3ccf936f28_2._value if not local_t2p_l2741_3ccf936f28_2._state else local_t2p_l2741_3ccf936f28_2.get()
        local_t2p_l2742_38df97f94f_3 = local_t2p_l2742_38df97f94f_3._value if not local_t2p_l2742_38df97f94f_3._state else local_t2p_l2742_38df97f94f_3.get()
        local_t2p_l2744_9172d369a0_5 = local_t2p_l2744_9172d369a0_5._value if not local_t2p_l2744_9172d369a0_5._state else local_t2p_l2744_9172d369a0_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938 = True
    try:
        value_7 = local_t2p_l2739_4a749b00f8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2740_876a097b68_1
        value_10 = local_t2p_l2744_9172d369a0_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2741_3ccf936f28_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2742_38df97f94f_3
        value_15 = _Cell(value_14)
        value_16 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_19404____aaecce7bac(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f = False
def fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f(state, local_t2p_l3206_86e2320245_0, local_t2p_l3207_a50bf9ca46_1, local_t2p_l3208_8c1ef64650_2, local_t2p_l3209_b4a043f9b4_3, local_t2p_l3210_afda40da82_4, local_t2p_l3211_90eb69b7e1_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f"
    if not _by_value:
        local_t2p_l3206_86e2320245_0 = local_t2p_l3206_86e2320245_0._value if not local_t2p_l3206_86e2320245_0._state else local_t2p_l3206_86e2320245_0.get()
        local_t2p_l3207_a50bf9ca46_1 = local_t2p_l3207_a50bf9ca46_1._value if not local_t2p_l3207_a50bf9ca46_1._state else local_t2p_l3207_a50bf9ca46_1.get()
        local_t2p_l3208_8c1ef64650_2 = local_t2p_l3208_8c1ef64650_2._value if not local_t2p_l3208_8c1ef64650_2._state else local_t2p_l3208_8c1ef64650_2.get()
        local_t2p_l3209_b4a043f9b4_3 = local_t2p_l3209_b4a043f9b4_3._value if not local_t2p_l3209_b4a043f9b4_3._state else local_t2p_l3209_b4a043f9b4_3.get()
        local_t2p_l3211_90eb69b7e1_5 = local_t2p_l3211_90eb69b7e1_5._value if not local_t2p_l3211_90eb69b7e1_5._state else local_t2p_l3211_90eb69b7e1_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f, unit_30ef3e2726d9, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f = True
    try:
        value_7 = local_t2p_l3206_86e2320245_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3207_a50bf9ca46_1
        value_10 = local_t2p_l3211_90eb69b7e1_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3208_8c1ef64650_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3209_b4a043f9b4_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l3211_90eb69b7e1_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59 = False
def fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59(state, local_t2p_l4011_c61b790fac_0, local_t2p_l4012_59799e1755_1, local_t2p_l4013_213f19be97_2, local_t2p_l4014_ca4dec885d_3, local_t2p_l4015_896f53eff5_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59"
    if not _by_value:
        local_t2p_l4011_c61b790fac_0 = local_t2p_l4011_c61b790fac_0._value if not local_t2p_l4011_c61b790fac_0._state else local_t2p_l4011_c61b790fac_0.get()
        local_t2p_l4012_59799e1755_1 = local_t2p_l4012_59799e1755_1._value if not local_t2p_l4012_59799e1755_1._state else local_t2p_l4012_59799e1755_1.get()
        local_t2p_l4013_213f19be97_2 = local_t2p_l4013_213f19be97_2._value if not local_t2p_l4013_213f19be97_2._state else local_t2p_l4013_213f19be97_2.get()
        local_t2p_l4015_896f53eff5_4 = local_t2p_l4015_896f53eff5_4._value if not local_t2p_l4015_896f53eff5_4._state else local_t2p_l4015_896f53eff5_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59 = True
    try:
        value_6 = local_t2p_l4011_c61b790fac_0
        value_7 = local_t2p_l4015_896f53eff5_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4012_59799e1755_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4013_213f19be97_2
        value_12 = _Cell(value_11)
        value_13 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_32214____12d4df3bd3(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab = False
def fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab(state, local_t2p_l4047_ae12ab8645_0, local_t2p_l4048_38dac2b284_1, local_t2p_l4049_aa483124f8_2, local_t2p_l4050_2d7bb8fdf4_3, local_t2p_l4051_1589f9db69_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab"
    if not _by_value:
        local_t2p_l4047_ae12ab8645_0 = local_t2p_l4047_ae12ab8645_0._value if not local_t2p_l4047_ae12ab8645_0._state else local_t2p_l4047_ae12ab8645_0.get()
        local_t2p_l4048_38dac2b284_1 = local_t2p_l4048_38dac2b284_1._value if not local_t2p_l4048_38dac2b284_1._state else local_t2p_l4048_38dac2b284_1.get()
        local_t2p_l4049_aa483124f8_2 = local_t2p_l4049_aa483124f8_2._value if not local_t2p_l4049_aa483124f8_2._state else local_t2p_l4049_aa483124f8_2.get()
        local_t2p_l4051_1589f9db69_4 = local_t2p_l4051_1589f9db69_4._value if not local_t2p_l4051_1589f9db69_4._state else local_t2p_l4051_1589f9db69_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab, unit_8e3a9c397fa9
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab = True
    try:
        value_6 = local_t2p_l4047_ae12ab8645_0
        value_7 = local_t2p_l4051_1589f9db69_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4048_38dac2b284_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4049_aa483124f8_2
        value_12 = _Cell(value_11)
        value_13 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_fn_32361____1d64bbe856(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32440____aa857bb958 = False
def fn_chunk_react_virtual_mjs_t2p_fn_32440____aa857bb958(state, local_t2p_l4061_953f86cb60_0, local_t2p_l4062_39dff84051_1, local_t2p_l4063_58c8096e68_2, local_t2p_l4064_890c9803ea_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32440____aa857bb958"
    if not _by_value:
        local_t2p_l4061_953f86cb60_0 = local_t2p_l4061_953f86cb60_0._value if not local_t2p_l4061_953f86cb60_0._state else local_t2p_l4061_953f86cb60_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32440____aa857bb958, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32440____aa857bb958:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32440____aa857bb958 = True
    try:
        value_5 = local_t2p_l4061_953f86cb60_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32518____73345f827b = False
def fn_chunk_react_virtual_mjs_t2p_fn_32518____73345f827b(state, local_t2p_l4079_6e5bc323ff_0, local_t2p_l4080_8e3b0506d0_1, local_t2p_l4081_8fae281898_2, local_t2p_l4082_a6c7bd623f_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32518____73345f827b"
    if not _by_value:
        local_t2p_l4079_6e5bc323ff_0 = local_t2p_l4079_6e5bc323ff_0._value if not local_t2p_l4079_6e5bc323ff_0._state else local_t2p_l4079_6e5bc323ff_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32518____73345f827b, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32518____73345f827b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32518____73345f827b = True
    try:
        value_5 = local_t2p_l4079_6e5bc323ff_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785 = False
def fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785(state, local_t2p_l4148_e82a84fde1_0, local_t2p_l4149_999e790ad6_1, local_t2p_l4150_0ba721710f_2, local_t2p_l4151_292d28aaaf_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785"
    if not _by_value:
        local_t2p_l4148_e82a84fde1_0 = local_t2p_l4148_e82a84fde1_0._value if not local_t2p_l4148_e82a84fde1_0._state else local_t2p_l4148_e82a84fde1_0.get()
        local_t2p_l4149_999e790ad6_1 = local_t2p_l4149_999e790ad6_1._value if not local_t2p_l4149_999e790ad6_1._state else local_t2p_l4149_999e790ad6_1.get()
        local_t2p_l4151_292d28aaaf_3 = local_t2p_l4151_292d28aaaf_3._value if not local_t2p_l4151_292d28aaaf_3._state else local_t2p_l4151_292d28aaaf_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785, unit_51fda80c043a, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785 = True
    try:
        value_5 = local_t2p_l4151_292d28aaaf_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l4148_e82a84fde1_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4149_999e790ad6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4151_292d28aaaf_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
