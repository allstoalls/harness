# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_window_drag_reca_bb98c6a23c = False
def fn_packages_client_web_src_window_drag_reca_bb98c6a23c(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_bb98c6a23c"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_bb98c6a23c, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_bb98c6a23c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_bb98c6a23c = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "doc", False, True)
        local_t2p_l5_b0cb50bf84_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scheduleFrame", False, True)
        local_t2p_l6_67104717c4_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "watchBox", False, True)
        local_t2p_l7_cf2c831fd4_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "geometry", True, True)
        local_t2p_l8_73d7c64049_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "boxes", False, True)
        local_t2p_l9_48b1474cb7_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scheduled", True, True)
        local_t2p_l10_bfb1783f2d_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "disposed", True, True)
        local_t2p_l11_3de17e38ad_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cancelPending", True, True)
        local_t2p_l12_ce5cecb714_19 = value_19
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "grace", True, True)
        local_t2p_l13_7c5e0b83ce_21 = value_21
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "measure", False, True)
        local_t2p_l14_1e0578a88a_23 = value_23
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arm", False, True)
        local_t2p_l15_c11a0aeb31_25 = value_25
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "schedule", False, True)
        local_t2p_l16_0ee134e0ea_27 = value_27
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "watchBoxes", False, True)
        local_t2p_l17_abcbcd630c_29 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "movesRows", False, True)
        local_t2p_l18_8601e4b9fd_31 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "onMotion", False, True)
        local_t2p_l19_4c1a73dcb3_33 = value_33
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "observer", False, True)
        local_t2p_l20_414de710bd_35 = value_35
        value_37 = local_t2p_l5_b0cb50bf84_5
        value_38 = local_t2p_l4_683efe3e44_3
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "document", True)
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39, True)
        value_41 = local_t2p_l5_b0cb50bf84_5
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "documentElement", True)
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "dataset", True)
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "platform", True)
        value_46 = "darwin"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_47, True)
        value_49 = not (value_48)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        if value_52:
            def value_53():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_packages_client_web_src_window_drag_reca_e2d0edc8c8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_53()
                return _Function(fn_packages_client_web_src_window_drag_reca_e2d0edc8c8, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_e2d0edc8c8), (state, ))
            value_54 = value_53()
            value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_54, True)
            raise _Return(value_55)
        else:
            pass
        value_56 = local_t2p_l6_67104717c4_7
        value_57 = local_t2p_l4_683efe3e44_3
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "scheduleFrame", True)
        local_t2p_l21_5df930dc86_58 = value_58
        value_60 = local_t2p_l21_5df930dc86_58
        value_61 = value_60.tag
        value_62 = value_61 == 0
        value_63 = value_62
        if not value_62:
            value_64 = local_t2p_l21_5df930dc86_58
            value_65 = value_64.tag
            value_66 = value_65 == 1
            value_63 = value_66
        if value_63:
            def value_68():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_packages_client_web_src_window_drag_reca_0d2e6b680f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_68()
                return _Function(fn_packages_client_web_src_window_drag_reca_0d2e6b680f, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_0d2e6b680f), (state, ))
            value_69 = value_68()
            value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_window_drag_recall_ts:8329", "defaultScheduleFrame", 1.0, "", True, True, value_69, True)
            value_67 = value_70
        else:
            value_71 = local_t2p_l21_5df930dc86_58
            value_67 = value_71
        value_72 = value_67
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_72, True)
        value_74 = local_t2p_l7_cf2c831fd4_9
        value_75 = local_t2p_l4_683efe3e44_3
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "watchBox", True)
        local_t2p_l22_ac72df1520_76 = value_76
        value_78 = local_t2p_l22_ac72df1520_76
        value_79 = value_78.tag
        value_80 = value_79 == 0
        value_81 = value_80
        if not value_80:
            value_82 = local_t2p_l22_ac72df1520_76
            value_83 = value_82.tag
            value_84 = value_83 == 1
            value_81 = value_84
        if value_81:
            def value_86():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_packages_client_web_src_window_drag_reca_5a4fd10380(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_86()
                return _Function(fn_packages_client_web_src_window_drag_reca_5a4fd10380, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_5a4fd10380), (state, ))
            value_87 = value_86()
            value_88 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_window_drag_recall_ts:8566", "defaultWatchBox", 2.0, "", True, True, value_87, True)
            value_85 = value_88
        else:
            value_89 = local_t2p_l22_ac72df1520_76
            value_85 = value_89
        value_90 = value_85
        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_90, True)
        value_92 = local_t2p_l8_73d7c64049_11
        value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_94 = _Vector([], 0)
        local_t2p_l23_70c7383ef8_94 = _Cell(value_94)
        value_96 = local_t2p_l23_70c7383ef8_94
        value_97 = value_96
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_93, value_97, True)
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_92, value_98, True)
        value_100 = local_t2p_l9_48b1474cb7_13
        value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_102 = _Vector([], 0)
        local_t2p_l24_80c640f929_102 = _Cell(value_102)
        value_104 = local_t2p_l24_80c640f929_102
        value_105 = value_104
        value_106 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_101, value_105, True)
        value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_106, True)
        value_108 = local_t2p_l10_bfb1783f2d_15
        value_109 = False
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
        value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_108, value_110, True)
        value_112 = local_t2p_l11_3de17e38ad_17
        value_113 = False
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_113,))
        value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_114, True)
        value_116 = local_t2p_l12_ce5cecb714_19
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_116, value_117, True)
        value_119 = local_t2p_l13_7c5e0b83ce_21
        value_120 = 0.0
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
        value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_121, True)
        value_123 = local_t2p_l14_1e0578a88a_23
        value_124 = local_t2p_l5_b0cb50bf84_5
        value_125 = _Cell(value_124)
        value_126 = local_t2p_l8_73d7c64049_11
        value_127 = _Cell(value_126)
        value_128 = local_t2p_l13_7c5e0b83ce_21
        value_129 = _Cell(value_128)
        value_130 = local_t2p_l16_0ee134e0ea_27
        value_131 = _Cell(value_130)
        value_132 = local_t2p_l17_abcbcd630c_29
        value_133 = _Cell(value_132)
        def value_134(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return fn_packages_client_web_src_window_drag_reca_869b976f05(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_135 = capture0._value if not capture0._state else capture0.get()
                value_136 = _Cell(value_135)
                value_137 = capture1._value if not capture1._state else capture1.get()
                value_138 = _Cell(value_137)
                value_139 = capture2._value if not capture2._state else capture2.get()
                value_140 = _Cell(value_139)
                value_141 = capture3._value if not capture3._state else capture3.get()
                value_142 = _Cell(value_141)
                value_143 = capture4._value if not capture4._state else capture4.get()
                value_144 = _Cell(value_143)
                return value_134(value_136, value_138, value_140, value_142, value_144)
            return _Function(fn_packages_client_web_src_window_drag_reca_869b976f05, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_869b976f05), (state, capture0, capture1, capture2, capture3, capture4,))
        value_145 = value_134(value_125, value_127, value_129, value_131, value_133)
        value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "measure", 0.0, "", False, True, value_145, True)
        value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_123, value_146, True)
        value_148 = local_t2p_l15_c11a0aeb31_25
        value_149 = local_t2p_l13_7c5e0b83ce_21
        value_150 = _Cell(value_149)
        value_151 = local_t2p_l16_0ee134e0ea_27
        value_152 = _Cell(value_151)
        def value_153(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_packages_client_web_src_window_drag_reca_015b93750b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_154 = capture0._value if not capture0._state else capture0.get()
                value_155 = _Cell(value_154)
                value_156 = capture1._value if not capture1._state else capture1.get()
                value_157 = _Cell(value_156)
                return value_153(value_155, value_157)
            return _Function(fn_packages_client_web_src_window_drag_reca_015b93750b, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_015b93750b), (state, capture0, capture1,))
        value_158 = value_153(value_150, value_152)
        value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "arm", 0.0, "", False, True, value_158, True)
        value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_148, value_159, True)
        value_161 = local_t2p_l16_0ee134e0ea_27
        value_162 = local_t2p_l6_67104717c4_7
        value_163 = _Cell(value_162)
        value_164 = local_t2p_l10_bfb1783f2d_15
        value_165 = _Cell(value_164)
        value_166 = local_t2p_l11_3de17e38ad_17
        value_167 = _Cell(value_166)
        value_168 = local_t2p_l12_ce5cecb714_19
        value_169 = _Cell(value_168)
        value_170 = local_t2p_l14_1e0578a88a_23
        value_171 = _Cell(value_170)
        def value_172(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return fn_packages_client_web_src_window_drag_reca_8dec3db02f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_173 = capture0._value if not capture0._state else capture0.get()
                value_174 = _Cell(value_173)
                value_175 = capture1._value if not capture1._state else capture1.get()
                value_176 = _Cell(value_175)
                value_177 = capture2._value if not capture2._state else capture2.get()
                value_178 = _Cell(value_177)
                value_179 = capture3._value if not capture3._state else capture3.get()
                value_180 = _Cell(value_179)
                value_181 = capture4._value if not capture4._state else capture4.get()
                value_182 = _Cell(value_181)
                return value_172(value_174, value_176, value_178, value_180, value_182)
            return _Function(fn_packages_client_web_src_window_drag_reca_8dec3db02f, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_8dec3db02f), (state, capture0, capture1, capture2, capture3, capture4,))
        value_183 = value_172(value_163, value_165, value_167, value_169, value_171)
        value_184 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "schedule", 0.0, "", False, True, value_183, True)
        value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_161, value_184, True)
        value_186 = local_t2p_l17_abcbcd630c_29
        value_187 = local_t2p_l7_cf2c831fd4_9
        value_188 = _Cell(value_187)
        value_189 = local_t2p_l9_48b1474cb7_13
        value_190 = _Cell(value_189)
        value_191 = local_t2p_l15_c11a0aeb31_25
        value_192 = _Cell(value_191)
        def value_193(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn_packages_client_web_src_window_drag_reca_183b78432d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_194 = capture0._value if not capture0._state else capture0.get()
                value_195 = _Cell(value_194)
                value_196 = capture1._value if not capture1._state else capture1.get()
                value_197 = _Cell(value_196)
                value_198 = capture2._value if not capture2._state else capture2.get()
                value_199 = _Cell(value_198)
                return value_193(value_195, value_197, value_199)
            return _Function(fn_packages_client_web_src_window_drag_reca_183b78432d, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_183b78432d), (state, capture0, capture1, capture2,))
        value_200 = value_193(value_188, value_190, value_192)
        value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "watchBoxes", 1.0, "", False, True, value_200, True)
        value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_201, True)
        value_203 = local_t2p_l18_8601e4b9fd_31
        def value_204():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_window_drag_reca_5c029d59aa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_204()
            return _Function(fn_packages_client_web_src_window_drag_reca_5c029d59aa, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_5c029d59aa), (state, ))
        value_205 = value_204()
        value_206 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "movesRows", 1.0, "", False, True, value_205, True)
        value_207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_203, value_206, True)
        value_208 = local_t2p_l19_4c1a73dcb3_33
        value_209 = local_t2p_l15_c11a0aeb31_25
        value_210 = _Cell(value_209)
        value_211 = local_t2p_l18_8601e4b9fd_31
        value_212 = _Cell(value_211)
        def value_213(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_packages_client_web_src_window_drag_reca_486f7b0972(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_214 = capture0._value if not capture0._state else capture0.get()
                value_215 = _Cell(value_214)
                value_216 = capture1._value if not capture1._state else capture1.get()
                value_217 = _Cell(value_216)
                return value_213(value_215, value_217)
            return _Function(fn_packages_client_web_src_window_drag_reca_486f7b0972, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_486f7b0972), (state, capture0, capture1,))
        value_218 = value_213(value_210, value_212)
        value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "onMotion", 1.0, "", False, True, value_218, True)
        value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_208, value_219, True)
        value_221 = local_t2p_l20_414de710bd_35
        value_222 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "MutationObserver", True, True)
        value_223 = local_t2p_l8_73d7c64049_11
        value_224 = _Cell(value_223)
        value_225 = local_t2p_l15_c11a0aeb31_25
        value_226 = _Cell(value_225)
        def value_227(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_packages_client_web_src_window_drag_reca_e31dc8e0d5(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_228 = capture0._value if not capture0._state else capture0.get()
                value_229 = _Cell(value_228)
                value_230 = capture1._value if not capture1._state else capture1.get()
                value_231 = _Cell(value_230)
                return value_227(value_229, value_231)
            return _Function(fn_packages_client_web_src_window_drag_reca_e31dc8e0d5, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_e31dc8e0d5), (state, capture0, capture1,))
        value_232 = value_227(value_224, value_226)
        value_233 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_232, True)
        value_234 = _Cell(value_233)
        value_235 = _Vector([value_234], 1)
        local_t2p_l25_e68f9c066f_235 = _Cell(value_235)
        value_237 = local_t2p_l25_e68f9c066f_235
        value_238 = value_237
        value_239 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_222, value_238, True)
        value_240 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_221, value_239, True)
        value_241 = local_t2p_l20_414de710bd_35
        value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241, True)
        local_t2p_l26_3953cfda15_242 = value_242
        value_244 = local_t2p_l26_3953cfda15_242
        value_245 = "observe"
        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
        value_247 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_244, value_246, True)
        local_t2p_l27_bbe1d21ecf_247 = value_247
        value_249 = local_t2p_l26_3953cfda15_242
        value_250 = local_t2p_l27_bbe1d21ecf_247
        value_251 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_249, value_250, True)
        local_t2p_l28_fa5f01525c_251 = value_251
        value_253 = local_t2p_l28_fa5f01525c_251
        value_254 = local_t2p_l26_3953cfda15_242
        value_255 = local_t2p_l27_bbe1d21ecf_247
        value_256 = local_t2p_l5_b0cb50bf84_5
        value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256, True)
        value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_257, "body", True)
        value_259 = _Cell(value_258)
        value_260 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l29_4c5d1997b2_260 = value_260
        value_262 = local_t2p_l29_4c5d1997b2_260
        value_263 = True
        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_263,))
        value_265 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_262, "subtree", value_264, True)
        value_266 = local_t2p_l29_4c5d1997b2_260
        value_267 = True
        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_267,))
        value_269 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_266, "childList", value_268, True)
        value_270 = local_t2p_l29_4c5d1997b2_260
        value_271 = True
        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_271,))
        value_273 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_270, "attributes", value_272, True)
        value_274 = local_t2p_l29_4c5d1997b2_260
        value_275 = True
        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
        value_277 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_274, "characterData", value_276, True)
        value_278 = local_t2p_l29_4c5d1997b2_260
        value_279 = value_278
        value_280 = _Cell(value_279)
        value_281 = _Vector([value_259, value_280], 2)
        local_t2p_l30_f4b3324412_281 = _Cell(value_281)
        value_283 = local_t2p_l30_f4b3324412_281
        value_284 = value_283
        value_285 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_253, value_254, value_255, value_284, True)
        value_286 = value_285
        value_287 = state.global_packages_client_web_src_window_drag_reca_49b7c10b36
        value_287 = value_287._value if not value_287._state else value_287.get()
        value_288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_287, "MOTION_EVENTS", True)
        value_289 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_288, True)
        local_t2p_l31_c45a39a612_289 = value_289
        value_291 = local_t2p_l31_c45a39a612_289
        value_292 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_291, 0.0, True)
        local_t2p_l32_adacdc6612_292 = value_292
        value_294 = None
        try:
            try:
                while True:
                    value_296 = local_t2p_l32_adacdc6612_292
                    value_297 = value_296 >= 0.0
                    value_298 = value_297
                    if not value_298:
                        break
                    try:
                        def value_299():
                            nonlocal local_t2p_l32_adacdc6612_292, local_t2p_l4_683efe3e44_3
                            value_300 = local_t2p_l31_c45a39a612_289
                            value_301 = local_t2p_l32_adacdc6612_292
                            value_302 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_300, value_301, True)
                            value_303 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_302, True)
                            local_t2p_l33_2273933e52_303 = value_303
                            value_305 = local_t2p_l5_b0cb50bf84_5
                            value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305, True)
                            local_t2p_l34_ff37ecc8ca_306 = value_306
                            value_308 = local_t2p_l34_ff37ecc8ca_306
                            value_309 = "addEventListener"
                            value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                            value_311 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_308, value_310, True)
                            local_t2p_l35_b2aa569bbd_311 = value_311
                            value_313 = local_t2p_l34_ff37ecc8ca_306
                            value_314 = local_t2p_l35_b2aa569bbd_311
                            value_315 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_313, value_314, True)
                            local_t2p_l36_817f2a98e4_315 = value_315
                            value_317 = local_t2p_l36_817f2a98e4_315
                            value_318 = local_t2p_l34_ff37ecc8ca_306
                            value_319 = local_t2p_l35_b2aa569bbd_311
                            value_320 = local_t2p_l33_2273933e52_303
                            value_321 = value_320
                            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                            value_323 = _Cell(value_322)
                            value_324 = local_t2p_l19_4c1a73dcb3_33
                            value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324, True)
                            value_326 = _Cell(value_325)
                            value_327 = True
                            value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                            value_329 = _Cell(value_328)
                            value_330 = _Vector([value_323, value_326, value_329], 3)
                            local_t2p_l37_91a9f6584d_330 = _Cell(value_330)
                            value_332 = local_t2p_l37_91a9f6584d_330
                            value_333 = value_332
                            value_334 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_317, value_318, value_319, value_333, True)
                            value_335 = value_334
                        value_299()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_336():
                            nonlocal local_t2p_l32_adacdc6612_292, local_t2p_l4_683efe3e44_3
                            value_337 = local_t2p_l31_c45a39a612_289
                            value_338 = local_t2p_l32_adacdc6612_292
                            value_339 = value_338 + 1.0
                            value_340 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_337, value_339, True)
                            local_t2p_l32_adacdc6612_292 = value_340
                        value_336()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_295:
                if value_295.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l38_1ba6fabe56_340 = _Cell(value_295.value)
                    value_342 = None
                    try:
                        try:
                            def value_344():
                                nonlocal local_t2p_l32_adacdc6612_292, local_t2p_l4_683efe3e44_3
                                value_345 = local_t2p_l31_c45a39a612_289
                                value_346 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_345, True)
                            value_344()
                        except _Thrown as value_343:
                            if value_343.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l39_f5e4bdac94_346 = _Cell(value_343.value)
                            else:
                                raise
                    except BaseException as value_343:
                        value_342 = value_343
                    if not isinstance(value_342, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_342):
                                pass
                        except BaseException as value_343:
                            value_342 = value_343
                    if value_342 is not None:
                        raise value_342
                    value_348 = local_t2p_l38_1ba6fabe56_340._value if not local_t2p_l38_1ba6fabe56_340._state else local_t2p_l38_1ba6fabe56_340.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_348, True)
                else:
                    raise
        except BaseException as value_295:
            value_294 = value_295
        if not isinstance(value_294, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_294):
                    value_349 = local_t2p_l31_c45a39a612_289
                    value_350 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_349, True)
            except BaseException as value_295:
                value_294 = value_295
        if value_294 is not None:
            raise value_294
        value_351 = local_t2p_l15_c11a0aeb31_25
        value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351, True)
        value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_354 = _Vector([], 0)
        local_t2p_l40_8779ef86a9_354 = _Cell(value_354)
        value_356 = local_t2p_l40_8779ef86a9_354
        value_357 = value_356
        value_358 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_352, value_353, value_357, "arm", True, True)
        value_359 = local_t2p_l5_b0cb50bf84_5
        value_360 = _Cell(value_359)
        value_361 = local_t2p_l8_73d7c64049_11
        value_362 = _Cell(value_361)
        value_363 = local_t2p_l9_48b1474cb7_13
        value_364 = _Cell(value_363)
        value_365 = local_t2p_l11_3de17e38ad_17
        value_366 = _Cell(value_365)
        value_367 = local_t2p_l12_ce5cecb714_19
        value_368 = _Cell(value_367)
        value_369 = local_t2p_l19_4c1a73dcb3_33
        value_370 = _Cell(value_369)
        value_371 = local_t2p_l20_414de710bd_35
        value_372 = _Cell(value_371)
        def value_373(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7, argument8, argument9, argument10):
                return fn_packages_client_web_src_window_drag_reca_d1c348cc68(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
            def clone():
                value_374 = capture0._value if not capture0._state else capture0.get()
                value_375 = _Cell(value_374)
                value_376 = capture1._value if not capture1._state else capture1.get()
                value_377 = _Cell(value_376)
                value_378 = capture2._value if not capture2._state else capture2.get()
                value_379 = _Cell(value_378)
                value_380 = capture3._value if not capture3._state else capture3.get()
                value_381 = _Cell(value_380)
                value_382 = capture4._value if not capture4._state else capture4.get()
                value_383 = _Cell(value_382)
                value_384 = capture5._value if not capture5._state else capture5.get()
                value_385 = _Cell(value_384)
                value_386 = capture6._value if not capture6._state else capture6.get()
                value_387 = _Cell(value_386)
                return value_373(value_375, value_377, value_379, value_381, value_383, value_385, value_387)
            return _Function(fn_packages_client_web_src_window_drag_reca_d1c348cc68, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_d1c348cc68), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_388 = value_373(value_360, value_362, value_364, value_366, value_368, value_370, value_372)
        value_389 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_388, True)
        raise _Return(value_389)
        value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_390)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_7da5f7eb4e = False
def fn_packages_client_web_src_window_drag_reca_7da5f7eb4e(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_7da5f7eb4e"
    if not _by_value:
        local_t2p_l44_98e87f3811_3 = local_t2p_l44_98e87f3811_3._value if not local_t2p_l44_98e87f3811_3._state else local_t2p_l44_98e87f3811_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_7da5f7eb4e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_7da5f7eb4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_7da5f7eb4e = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rect", False, True)
        local_t2p_l45_43479e4ff3_5 = value_5
        value_7 = local_t2p_l45_43479e4ff3_5
        value_8 = local_t2p_l44_98e87f3811_3
        local_t2p_l46_1d7e83e9bb_8 = value_8
        value_10 = local_t2p_l46_1d7e83e9bb_8
        value_11 = "getBoundingClientRect"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l47_e24738c294_13 = value_13
        value_15 = local_t2p_l46_1d7e83e9bb_8
        value_16 = local_t2p_l47_e24738c294_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l48_6e13c3f6c3_17 = value_17
        value_19 = local_t2p_l48_6e13c3f6c3_17
        value_20 = local_t2p_l46_1d7e83e9bb_8
        value_21 = local_t2p_l47_e24738c294_13
        value_22 = _Vector([], 0)
        local_t2p_l49_dfa465f779_22 = _Cell(value_22)
        value_24 = local_t2p_l49_dfa465f779_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_25, True)
        value_27 = value_26
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_27, True)
        value_29 = ""
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = local_t2p_l45_43479e4ff3_5
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "x", True)
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_33, True)
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_30, value_34, True)
        value_36 = ","
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = local_t2p_l45_43479e4ff3_5
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "y", True)
        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_40, True)
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_37, value_41, True)
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_35, value_42, True)
        value_44 = ","
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = local_t2p_l45_43479e4ff3_5
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "width", True)
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_48, True)
        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_49, True)
        value_51 = ","
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = local_t2p_l45_43479e4ff3_5
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "height", True)
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_55, True)
        value_57 = ""
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_56, value_58, True)
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_52, value_59, True)
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_60, True)
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_43, value_61, True)
        return value_62
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_63
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_4bf1ff09e1 = False
def fn_packages_client_web_src_window_drag_reca_4bf1ff09e1(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3, local_t2p_l54_0591951947_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_4bf1ff09e1"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_3 = local_t2p_l53_5fc9cb59f5_3._value if not local_t2p_l53_5fc9cb59f5_3._state else local_t2p_l53_5fc9cb59f5_3.get()
        local_t2p_l54_0591951947_4 = local_t2p_l54_0591951947_4._value if not local_t2p_l54_0591951947_4._state else local_t2p_l54_0591951947_4.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_4bf1ff09e1, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f09182f196e, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_4bf1ff09e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_4bf1ff09e1 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "target", False, True)
        local_t2p_l55_88de113ff7_6 = value_6
        value_8 = local_t2p_l53_5fc9cb59f5_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "attributeName", True)
        value_10 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, "RECALL_MARK", "RECALL_MARK", True)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = False
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
            raise _Return(value_17)
        else:
            pass
        value_18 = _Vector([], 0)
        local_t2p_l56_3eec12e389_18 = _Cell(value_18)
        value_20 = local_t2p_l56_3eec12e389_18
        value_21 = local_t2p_l53_5fc9cb59f5_3
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "addedNodes", True)
        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_20, value_22, True)
        value_24 = local_t2p_l56_3eec12e389_18
        value_25 = local_t2p_l53_5fc9cb59f5_3
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "removedNodes", True)
        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_24, value_26, True)
        value_28 = local_t2p_l56_3eec12e389_18
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_30, True)
        local_t2p_l57_b6d032597d_31 = value_31
        value_33 = local_t2p_l57_b6d032597d_31
        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_33, 0.0, True)
        local_t2p_l58_6c79e4146d_34 = value_34
        value_36 = None
        try:
            try:
                while True:
                    value_38 = local_t2p_l58_6c79e4146d_34
                    value_39 = value_38 >= 0.0
                    value_40 = value_39
                    if not value_40:
                        break
                    try:
                        def value_41():
                            nonlocal local_t2p_l53_5fc9cb59f5_3, local_t2p_l54_0591951947_4, local_t2p_l58_6c79e4146d_34
                            value_42 = local_t2p_l57_b6d032597d_31
                            value_43 = local_t2p_l58_6c79e4146d_34
                            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_42, value_43, True)
                            local_t2p_l59_1390630493_44 = value_44
                            value_46 = local_t2p_l59_1390630493_44
                            value_47 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Element", True, True)
                            value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_46, value_47, True)
                            value_49 = value_48
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                            local_t2p_l60_9f8a8b22eb_50 = value_50
                            value_52 = local_t2p_l60_9f8a8b22eb_50
                            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
                            if value_53:
                                value_55 = local_t2p_l59_1390630493_44
                                local_t2p_l61_2f58a2b6a6_55 = value_55
                                value_57 = local_t2p_l61_2f58a2b6a6_55
                                value_58 = "matches"
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
                                local_t2p_l62_b3013a9588_60 = value_60
                                value_62 = local_t2p_l61_2f58a2b6a6_55
                                value_63 = local_t2p_l62_b3013a9588_60
                                value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
                                local_t2p_l63_db453540ac_64 = value_64
                                value_66 = local_t2p_l63_db453540ac_64
                                value_67 = local_t2p_l61_2f58a2b6a6_55
                                value_68 = local_t2p_l62_b3013a9588_60
                                value_69 = state.global_packages_client_web_src_window_drag_reca_5218dbbd3f
                                value_69 = value_69._value if not value_69._state else value_69.get()
                                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_69, "ROW_SELECTOR", True)
                                value_71 = _Cell(value_70)
                                value_72 = _Vector([value_71], 1)
                                local_t2p_l64_adcd6ff785_72 = _Cell(value_72)
                                value_74 = local_t2p_l64_adcd6ff785_72
                                value_75 = value_74
                                value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_75, True)
                                value_77 = value_76
                                local_t2p_l65_f9c133897b_77 = value_77
                                value_79 = local_t2p_l65_f9c133897b_77
                                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
                                if value_80:
                                    value_82 = local_t2p_l65_f9c133897b_77
                                    value_81 = value_82
                                else:
                                    value_83 = local_t2p_l59_1390630493_44
                                    local_t2p_l66_5e235f308e_83 = value_83
                                    value_85 = local_t2p_l66_5e235f308e_83
                                    value_86 = "querySelector"
                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                    value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_85, value_87, True)
                                    local_t2p_l67_c324e1f797_88 = value_88
                                    value_90 = local_t2p_l66_5e235f308e_83
                                    value_91 = local_t2p_l67_c324e1f797_88
                                    value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_90, value_91, True)
                                    local_t2p_l68_7c1e8a52bd_92 = value_92
                                    value_94 = local_t2p_l68_7c1e8a52bd_92
                                    value_95 = local_t2p_l66_5e235f308e_83
                                    value_96 = local_t2p_l67_c324e1f797_88
                                    value_97 = state.global_packages_client_web_src_window_drag_reca_5218dbbd3f
                                    value_97 = value_97._value if not value_97._state else value_97.get()
                                    value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_97, "ROW_SELECTOR", True)
                                    value_99 = _Cell(value_98)
                                    value_100 = _Vector([value_99], 1)
                                    local_t2p_l69_b7c6e616fa_100 = _Cell(value_100)
                                    value_102 = local_t2p_l69_b7c6e616fa_100
                                    value_103 = value_102
                                    value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_94, value_95, value_96, value_103, True)
                                    value_105 = value_104
                                    value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    value_107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_105, value_106, True)
                                    value_108 = not (value_107)
                                    value_109 = value_108
                                    value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
                                    value_81 = value_110
                                value_111 = value_81
                                value_54 = value_111
                            else:
                                value_112 = local_t2p_l60_9f8a8b22eb_50
                                value_54 = value_112
                            value_113 = value_54
                            value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_113, True)
                            if value_114:
                                value_115 = True
                                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                                raise _Return(value_116)
                            else:
                                pass
                        value_41()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_117():
                            nonlocal local_t2p_l53_5fc9cb59f5_3, local_t2p_l54_0591951947_4, local_t2p_l58_6c79e4146d_34
                            value_118 = local_t2p_l57_b6d032597d_31
                            value_119 = local_t2p_l58_6c79e4146d_34
                            value_120 = value_119 + 1.0
                            value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_118, value_120, True)
                            local_t2p_l58_6c79e4146d_34 = value_121
                        value_117()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_37:
                if value_37.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l70_df915044d4_121 = _Cell(value_37.value)
                    value_123 = None
                    try:
                        try:
                            def value_125():
                                nonlocal local_t2p_l53_5fc9cb59f5_3, local_t2p_l54_0591951947_4, local_t2p_l58_6c79e4146d_34
                                value_126 = local_t2p_l57_b6d032597d_31
                                value_127 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_126, True)
                            value_125()
                        except _Thrown as value_124:
                            if value_124.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l71_410ee583b3_127 = _Cell(value_124.value)
                            else:
                                raise
                    except BaseException as value_124:
                        value_123 = value_124
                    if not isinstance(value_123, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_123):
                                pass
                        except BaseException as value_124:
                            value_123 = value_124
                    if value_123 is not None:
                        raise value_123
                    value_129 = local_t2p_l70_df915044d4_121._value if not local_t2p_l70_df915044d4_121._state else local_t2p_l70_df915044d4_121.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_129, True)
                else:
                    raise
        except BaseException as value_37:
            value_36 = value_37
        if not isinstance(value_36, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_36):
                    value_130 = local_t2p_l57_b6d032597d_31
                    value_131 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_130, True)
            except BaseException as value_37:
                value_36 = value_37
        if value_36 is not None:
            raise value_36
        value_132 = local_t2p_l55_88de113ff7_6
        value_133 = local_t2p_l53_5fc9cb59f5_3
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "target", True)
        value_135 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Element", True, True)
        value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_134, value_135, True)
        value_137 = value_136
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_137,))
        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138, True)
        if value_139:
            value_141 = local_t2p_l53_5fc9cb59f5_3
            value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_141, "target", True)
            value_140 = value_142
        else:
            value_143 = local_t2p_l53_5fc9cb59f5_3
            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_143, "target", True)
            value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "parentElement", True)
            value_140 = value_145
        value_146 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_140, True)
        value_147 = local_t2p_l55_88de113ff7_6
        value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_150 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_148, value_149, True)
        value_151 = value_150
        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_151,))
        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_152, True)
        if value_153:
            value_154 = False
            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
            raise _Return(value_155)
        else:
            pass
        value_156 = local_t2p_l53_5fc9cb59f5_3
        value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_156, "type", True)
        value_158 = "childList"
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
        value_160 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_157, value_159, True)
        value_161 = value_160
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_161,))
        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_162, True)
        if value_163:
            value_164 = local_t2p_l54_0591951947_4
            value_165 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_164, True)
            local_t2p_l72_8a8b358134_165 = value_165
            value_167 = local_t2p_l72_8a8b358134_165
            value_168 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_167, 0.0, True)
            local_t2p_l73_0c46b7f83c_168 = value_168
            value_170 = None
            try:
                try:
                    def value_172():
                        nonlocal local_t2p_l53_5fc9cb59f5_3, local_t2p_l54_0591951947_4, local_t2p_l73_0c46b7f83c_168
                        while True:
                            value_173 = local_t2p_l73_0c46b7f83c_168
                            value_174 = value_173 >= 0.0
                            value_175 = value_174
                            if not value_175:
                                break
                            try:
                                value_176 = local_t2p_l72_8a8b358134_165
                                value_177 = local_t2p_l73_0c46b7f83c_168
                                value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_176, value_177, True)
                                local_t2p_l74_dfd2936577_178 = value_178
                                value_180 = local_t2p_l55_88de113ff7_6
                                value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180, True)
                                local_t2p_l75_8904cfc5f1_181 = value_181
                                value_183 = local_t2p_l75_8904cfc5f1_181
                                value_184 = "contains"
                                value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                                value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_183, value_185, True)
                                local_t2p_l76_7abea40ec6_186 = value_186
                                value_188 = local_t2p_l75_8904cfc5f1_181
                                value_189 = local_t2p_l76_7abea40ec6_186
                                value_190 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_188, value_189, True)
                                local_t2p_l77_93acd82ba8_190 = value_190
                                value_192 = local_t2p_l77_93acd82ba8_190
                                value_193 = local_t2p_l75_8904cfc5f1_181
                                value_194 = local_t2p_l76_7abea40ec6_186
                                value_195 = local_t2p_l74_dfd2936577_178
                                value_196 = _Cell(value_195)
                                value_197 = _Vector([value_196], 1)
                                local_t2p_l78_74f2c69a00_197 = _Cell(value_197)
                                value_199 = local_t2p_l78_74f2c69a00_197
                                value_200 = value_199
                                value_201 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_192, value_193, value_194, value_200, True)
                                value_202 = value_201
                                value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_202, True)
                                if value_203:
                                    value_204 = True
                                    value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                                    raise _Return(value_205)
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_206 = local_t2p_l72_8a8b358134_165
                                value_207 = local_t2p_l73_0c46b7f83c_168
                                value_208 = value_207 + 1.0
                                value_209 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_206, value_208, True)
                                local_t2p_l73_0c46b7f83c_168 = value_209
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_172()
                except _Thrown as value_171:
                    if value_171.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l79_e582939d8a_209 = _Cell(value_171.value)
                        value_211 = None
                        try:
                            try:
                                def value_213():
                                    nonlocal local_t2p_l53_5fc9cb59f5_3, local_t2p_l54_0591951947_4, local_t2p_l73_0c46b7f83c_168
                                    value_214 = local_t2p_l72_8a8b358134_165
                                    value_215 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_214, True)
                                value_213()
                            except _Thrown as value_212:
                                if value_212.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l80_57d75c6e32_215 = _Cell(value_212.value)
                                else:
                                    raise
                        except BaseException as value_212:
                            value_211 = value_212
                        if not isinstance(value_211, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_211):
                                    pass
                            except BaseException as value_212:
                                value_211 = value_212
                        if value_211 is not None:
                            raise value_211
                        value_217 = local_t2p_l79_e582939d8a_209._value if not local_t2p_l79_e582939d8a_209._state else local_t2p_l79_e582939d8a_209.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_217, True)
                    else:
                        raise
            except BaseException as value_171:
                value_170 = value_171
            if not isinstance(value_170, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_170):
                        def value_218():
                            nonlocal local_t2p_l53_5fc9cb59f5_3, local_t2p_l54_0591951947_4, local_t2p_l73_0c46b7f83c_168
                            value_219 = local_t2p_l72_8a8b358134_165
                            value_220 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_219, True)
                        value_218()
                except BaseException as value_171:
                    value_170 = value_171
            if value_170 is not None:
                raise value_170
            value_221 = False
            value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_221,))
            raise _Return(value_222)
        else:
            pass
        value_223 = local_t2p_l55_88de113ff7_6
        value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223, True)
        local_t2p_l81_ac80d6242e_224 = value_224
        value_226 = local_t2p_l81_ac80d6242e_224
        value_227 = "closest"
        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
        value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_226, value_228, True)
        local_t2p_l82_620cd159b2_229 = value_229
        value_231 = local_t2p_l81_ac80d6242e_224
        value_232 = local_t2p_l82_620cd159b2_229
        value_233 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_231, value_232, True)
        local_t2p_l83_8862fa430a_233 = value_233
        value_235 = local_t2p_l83_8862fa430a_233
        value_236 = local_t2p_l81_ac80d6242e_224
        value_237 = local_t2p_l82_620cd159b2_229
        value_238 = state.global_packages_client_web_src_window_drag_reca_5218dbbd3f
        value_238 = value_238._value if not value_238._state else value_238.get()
        value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_238, "ROW_SELECTOR", True)
        value_240 = _Cell(value_239)
        value_241 = _Vector([value_240], 1)
        local_t2p_l84_b80febd6a6_241 = _Cell(value_241)
        value_243 = local_t2p_l84_b80febd6a6_241
        value_244 = value_243
        value_245 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_235, value_236, value_237, value_244, True)
        value_246 = value_245
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_248 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_246, value_247, True)
        value_249 = not (value_248)
        value_250 = value_249
        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_250,))
        local_t2p_l85_d19e62c43f_251 = value_251
        value_253 = local_t2p_l85_d19e62c43f_251
        value_254 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_253, True)
        if value_254:
            value_256 = local_t2p_l85_d19e62c43f_251
            value_255 = value_256
        else:
            value_257 = local_t2p_l55_88de113ff7_6
            value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257, True)
            local_t2p_l86_e42fdd540d_258 = value_258
            value_260 = local_t2p_l86_e42fdd540d_258
            value_261 = "querySelector"
            value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
            value_263 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_260, value_262, True)
            local_t2p_l87_b8501ed3b0_263 = value_263
            value_265 = local_t2p_l86_e42fdd540d_258
            value_266 = local_t2p_l87_b8501ed3b0_263
            value_267 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_265, value_266, True)
            local_t2p_l88_53a4f681e3_267 = value_267
            value_269 = local_t2p_l88_53a4f681e3_267
            value_270 = local_t2p_l86_e42fdd540d_258
            value_271 = local_t2p_l87_b8501ed3b0_263
            value_272 = state.global_packages_client_web_src_window_drag_reca_5218dbbd3f
            value_272 = value_272._value if not value_272._state else value_272.get()
            value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_272, "ROW_SELECTOR", True)
            value_274 = _Cell(value_273)
            value_275 = _Vector([value_274], 1)
            local_t2p_l89_8ab40717a2_275 = _Cell(value_275)
            value_277 = local_t2p_l89_8ab40717a2_275
            value_278 = value_277
            value_279 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_269, value_270, value_271, value_278, True)
            value_280 = value_279
            value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_282 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_280, value_281, True)
            value_283 = not (value_282)
            value_284 = value_283
            value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_284,))
            value_255 = value_285
        value_286 = value_255
        raise _Return(value_286)
        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_287)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_04dc038f94 = False
def fn_packages_client_web_src_window_drag_reca_04dc038f94(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_04dc038f94"
    if not _by_value:
        local_t2p_l93_bae8f70828_3 = local_t2p_l93_bae8f70828_3._value if not local_t2p_l93_bae8f70828_3._state else local_t2p_l93_bae8f70828_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_04dc038f94, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_04dc038f94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_04dc038f94 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "handle", False, True)
        local_t2p_l94_457d2acd90_5 = value_5
        value_7 = local_t2p_l94_457d2acd90_5
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "requestAnimationFrame", True, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l93_bae8f70828_3
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l95_83189293b8_12 = _Cell(value_12)
        value_14 = local_t2p_l95_83189293b8_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "requestAnimationFrame", True, True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_16, True)
        value_18 = local_t2p_l94_457d2acd90_5
        value_19 = _Cell(value_18)
        def value_20(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_packages_client_web_src_window_drag_reca_549d561f45(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _Cell(value_21)
                return value_20(value_22)
            return _Function(fn_packages_client_web_src_window_drag_reca_549d561f45, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_549d561f45), (state, capture0,))
        value_23 = value_20(value_19)
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_23, True)
        return value_24
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_743c40bf4a = False
def fn_packages_client_web_src_window_drag_reca_743c40bf4a(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2, local_t2p_l99_92f082e013_3, local_t2p_l100_b145b592de_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_743c40bf4a"
    if not _by_value:
        local_t2p_l99_92f082e013_3 = local_t2p_l99_92f082e013_3._value if not local_t2p_l99_92f082e013_3._state else local_t2p_l99_92f082e013_3.get()
        local_t2p_l100_b145b592de_4 = local_t2p_l100_b145b592de_4._value if not local_t2p_l100_b145b592de_4._state else local_t2p_l100_b145b592de_4.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_743c40bf4a, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_743c40bf4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_743c40bf4a = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "observer", False, True)
        local_t2p_l101_11840e347f_6 = value_6
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "ResizeObserver", True, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = "function"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            def value_18():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_packages_client_web_src_window_drag_reca_ffe4d8d972(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_18()
                return _Function(fn_packages_client_web_src_window_drag_reca_ffe4d8d972, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_ffe4d8d972), (state, ))
            value_19 = value_18()
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l101_11840e347f_6
        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "ResizeObserver", True, True)
        value_23 = local_t2p_l100_b145b592de_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l102_cfdbf1cea5_25 = _Cell(value_25)
        value_27 = local_t2p_l102_cfdbf1cea5_25
        value_28 = value_27
        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_22, value_28, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_29, True)
        value_31 = local_t2p_l101_11840e347f_6
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
        local_t2p_l103_c6600a5705_32 = value_32
        value_34 = local_t2p_l103_c6600a5705_32
        value_35 = "observe"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l104_7e36effbcb_37 = value_37
        value_39 = local_t2p_l103_c6600a5705_32
        value_40 = local_t2p_l104_7e36effbcb_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l105_94afa48e74_41 = value_41
        value_43 = local_t2p_l105_94afa48e74_41
        value_44 = local_t2p_l103_c6600a5705_32
        value_45 = local_t2p_l104_7e36effbcb_37
        value_46 = local_t2p_l99_92f082e013_3
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_47], 1)
        local_t2p_l106_ce297db04e_48 = _Cell(value_48)
        value_50 = local_t2p_l106_ce297db04e_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_51, True)
        value_53 = value_52
        value_54 = local_t2p_l101_11840e347f_6
        value_55 = _Cell(value_54)
        def value_56(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_packages_client_web_src_window_drag_reca_8ad6dbf7f8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_57 = capture0._value if not capture0._state else capture0.get()
                value_58 = _Cell(value_57)
                return value_56(value_58)
            return _Function(fn_packages_client_web_src_window_drag_reca_8ad6dbf7f8, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_8ad6dbf7f8), (state, capture0,))
        value_59 = value_56(value_55)
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_59, True)
        return value_60
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_dadd93e29c = False
def fn_packages_client_web_src_window_drag_reca_dadd93e29c(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_reca_dadd93e29c"
    global _linked_fn_packages_client_web_src_window_drag_reca_dadd93e29c, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f09182f196e, unit_5f1acd6a945c, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_dadd93e29c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_dadd93e29c = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_reca_5218dbbd3f
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = "["
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2,))
        value_4 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "DRAG_MARK", "DRAG_MARK", True)
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_5, True)
        value_7 = "]"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_6, value_8, True)
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_3, value_9, True)
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_13, True)
        value_15 = state.global_packages_client_web_src_window_drag_reca_65846aa729
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = 2.0
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17, True)
        value_19 = state.global_packages_client_web_src_window_drag_reca_49b7c10b36
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = "transitionstart"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = _Cell(value_21)
        value_23 = "transitionend"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = _Cell(value_24)
        value_26 = "animationstart"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = _Cell(value_27)
        value_29 = "animationend"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_22, value_25, value_28, value_31], 4)
        local_t2p_l107_4e12ac27c8_32 = _Cell(value_32)
        value_34 = local_t2p_l107_4e12ac27c8_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_35, True)
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_7299ff61d2 = False
def fn_packages_client_web_src_window_drag_reca_7299ff61d2(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_7299ff61d2"
    global _linked_fn_packages_client_web_src_window_drag_reca_7299ff61d2, unit_5f09182f196e
    if not _linked_fn_packages_client_web_src_window_drag_reca_7299ff61d2:
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        _linked_fn_packages_client_web_src_window_drag_reca_7299ff61d2 = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l108_d9cd7b3475_3 = _Cell(value_3)
        value_5 = local_t2p_l108_d9cd7b3475_3
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_dfd0d64fe3 = False
def fn_packages_client_web_src_window_drag_reca_dfd0d64fe3(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_reca_dfd0d64fe3"
    global _linked_fn_packages_client_web_src_window_drag_reca_dfd0d64fe3, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_dfd0d64fe3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_dfd0d64fe3 = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_92977b8591 = False
def fn_packages_client_web_src_window_drag_reca_92977b8591(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_92977b8591"
    global _linked_fn_packages_client_web_src_window_drag_reca_92977b8591, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_window_drag_reca_92977b8591:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_window_drag_reca_92977b8591 = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_window_drag_reca_6d525cc8a2(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_window_drag_reca_6d525cc8a2, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_6d525cc8a2), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "installWindowDragRecall", value_1, "installWindowDragRecall_2044", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l109_9cb708f1bd_6 = _Cell(value_6)
        value_8 = local_t2p_l109_9cb708f1bd_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_a0963dd5e9 = False
def fn_packages_client_web_src_window_drag_reca_a0963dd5e9(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_a0963dd5e9"
    global _linked_fn_packages_client_web_src_window_drag_reca_a0963dd5e9, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_window_drag_reca_a0963dd5e9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_window_drag_reca_a0963dd5e9 = True
    try:
        def value_1():
            def invoke():
                return fn_packages_client_web_src_window_drag_reca_e6a142e165(state)
            def clone():
                return value_1()
            return _Function(fn_packages_client_web_src_window_drag_reca_e6a142e165, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_e6a142e165), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "DRAG_MARK", "./regions.ts", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_packages_client_web_src_window_drag_reca_e6a142e165(state)
            def clone():
                return value_5()
            return _Function(fn_packages_client_web_src_window_drag_reca_e6a142e165, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_e6a142e165), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "RECALL_MARK", "./regions.ts", value_6, True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_8], 2)
        local_t2p_l110_ea352cdc7a_9 = _Cell(value_9)
        value_11 = local_t2p_l110_ea352cdc7a_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_e6a142e165 = False
def fn_packages_client_web_src_window_drag_reca_e6a142e165(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_e6a142e165"
    global _linked_fn_packages_client_web_src_window_drag_reca_e6a142e165, unit_5f09182f196e
    if not _linked_fn_packages_client_web_src_window_drag_reca_e6a142e165:
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        _linked_fn_packages_client_web_src_window_drag_reca_e6a142e165 = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_window_drag_reca_8451ed23f8 = False
def fn_packages_client_web_src_window_drag_reca_8451ed23f8(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2):
    "Generated function: fn_packages_client_web_src_window_drag_reca_8451ed23f8"
    global _linked_fn_packages_client_web_src_window_drag_reca_8451ed23f8, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_8451ed23f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_8451ed23f8 = True
    _leaf_result = None
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_4
    return _leaf_result

def fn_packages_client_web_src_window_drag_reca_e2d0edc8c8(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_e2d0edc8c8"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_0 = local_t2p_l114_c1b047f1d0_0._value if not local_t2p_l114_c1b047f1d0_0._state else local_t2p_l114_c1b047f1d0_0.get()
        local_t2p_l115_7d3eede67d_1 = local_t2p_l115_7d3eede67d_1._value if not local_t2p_l115_7d3eede67d_1._state else local_t2p_l115_7d3eede67d_1.get()
        local_t2p_l117_eddef7ff3e_3 = local_t2p_l117_eddef7ff3e_3._value if not local_t2p_l117_eddef7ff3e_3._state else local_t2p_l117_eddef7ff3e_3.get()
    try:
        value_5 = local_t2p_l117_eddef7ff3e_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l114_c1b047f1d0_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l115_7d3eede67d_1
        value_10 = _Cell(value_9)
        value_11 = fn_packages_client_web_src_window_drag_reca_8451ed23f8(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_0d2e6b680f = False
def fn_packages_client_web_src_window_drag_reca_0d2e6b680f(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_0d2e6b680f"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l121_e79894b9e9_3 = local_t2p_l121_e79894b9e9_3._value if not local_t2p_l121_e79894b9e9_3._state else local_t2p_l121_e79894b9e9_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_0d2e6b680f, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_0d2e6b680f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_0d2e6b680f = True
    try:
        value_5 = local_t2p_l119_ee62bc8e3f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l121_e79894b9e9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l118_0f6ac37989_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l121_e79894b9e9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_packages_client_web_src_window_drag_reca_04dc038f94(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_5a4fd10380 = False
def fn_packages_client_web_src_window_drag_reca_5a4fd10380(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_5a4fd10380"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
        local_t2p_l123_b768544202_1 = local_t2p_l123_b768544202_1._value if not local_t2p_l123_b768544202_1._state else local_t2p_l123_b768544202_1.get()
        local_t2p_l125_dfc203f750_3 = local_t2p_l125_dfc203f750_3._value if not local_t2p_l125_dfc203f750_3._state else local_t2p_l125_dfc203f750_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_5a4fd10380, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_5a4fd10380:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_5a4fd10380 = True
    try:
        value_5 = local_t2p_l123_b768544202_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l125_dfc203f750_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l122_6062ad4e09_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l125_dfc203f750_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l125_dfc203f750_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_packages_client_web_src_window_drag_reca_743c40bf4a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_d949b2d32c = False
def fn_packages_client_web_src_window_drag_reca_d949b2d32c(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_d949b2d32c"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
        local_t2p_l129_56603719a4_3 = local_t2p_l129_56603719a4_3._value if not local_t2p_l129_56603719a4_3._state else local_t2p_l129_56603719a4_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_d949b2d32c, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_d949b2d32c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_d949b2d32c = True
    try:
        value_5 = local_t2p_l127_ca7e0756c7_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l129_56603719a4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l126_a538c967b7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l129_56603719a4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_packages_client_web_src_window_drag_reca_7da5f7eb4e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_6d3958e683 = False
def fn_packages_client_web_src_window_drag_reca_6d3958e683(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_6d3958e683"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_3 = local_t2p_l133_93c8fd8dd5_3._value if not local_t2p_l133_93c8fd8dd5_3._state else local_t2p_l133_93c8fd8dd5_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_6d3958e683, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_6d3958e683:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_6d3958e683 = True
    try:
        value_5 = local_t2p_l133_93c8fd8dd5_3
        value_6 = _Cell(value_5)
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_window_drag_reca_d949b2d32c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_window_drag_reca_d949b2d32c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_d949b2d32c), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_window_drag_recall_ts:6178", "readBox", 1.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l133_93c8fd8dd5_3
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l134_a802cd0be7_13 = _Cell(value_13)
        value_15 = local_t2p_l134_a802cd0be7_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_16, "readBox", True, True)
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_6, value_18], 2)
        local_t2p_l135_096085a258_19 = _Cell(value_19)
        value_21 = local_t2p_l135_096085a258_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_449e0455f5 = False
def fn_packages_client_web_src_window_drag_reca_449e0455f5(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_449e0455f5"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
        local_t2p_l139_5521bc3a57_3 = local_t2p_l139_5521bc3a57_3._value if not local_t2p_l139_5521bc3a57_3._state else local_t2p_l139_5521bc3a57_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_449e0455f5, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_449e0455f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_449e0455f5 = True
    try:
        value_5 = local_t2p_l139_5521bc3a57_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l136_ae846fa7aa_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l137_81d478ef98_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l139_5521bc3a57_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_packages_client_web_src_window_drag_reca_6d3958e683(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_708fb0754a = False
def fn_packages_client_web_src_window_drag_reca_708fb0754a(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4, local_t2p_l145_0cd52f4c23_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_708fb0754a"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
        local_t2p_l145_0cd52f4c23_5 = local_t2p_l145_0cd52f4c23_5._value if not local_t2p_l145_0cd52f4c23_5._state else local_t2p_l145_0cd52f4c23_5.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_708fb0754a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_708fb0754a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_708fb0754a = True
    try:
        value_7 = local_t2p_l140_e536a2cffc_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        local_t2p_l146_e0c98ecf34_8 = value_8
        value_10 = local_t2p_l146_e0c98ecf34_8
        value_11 = "get"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l147_f90dc91665_13 = value_13
        value_15 = local_t2p_l146_e0c98ecf34_8
        value_16 = local_t2p_l147_f90dc91665_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l148_6d4368a803_17 = value_17
        value_19 = local_t2p_l148_6d4368a803_17
        value_20 = local_t2p_l146_e0c98ecf34_8
        value_21 = local_t2p_l147_f90dc91665_13
        value_22 = local_t2p_l145_0cd52f4c23_5
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l149_a3697c3e83_24 = _Cell(value_24)
        value_26 = local_t2p_l149_a3697c3e83_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_27, True)
        value_29 = value_28
        value_30 = local_t2p_l141_870182163f_1
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        local_t2p_l150_e87f8ce08f_31 = value_31
        value_33 = local_t2p_l150_e87f8ce08f_31
        value_34 = "get"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
        local_t2p_l151_9fc4f6207a_36 = value_36
        value_38 = local_t2p_l150_e87f8ce08f_31
        value_39 = local_t2p_l151_9fc4f6207a_36
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
        local_t2p_l152_3241db987f_40 = value_40
        value_42 = local_t2p_l152_3241db987f_40
        value_43 = local_t2p_l150_e87f8ce08f_31
        value_44 = local_t2p_l151_9fc4f6207a_36
        value_45 = local_t2p_l145_0cd52f4c23_5
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_46], 1)
        local_t2p_l153_32630c5be0_47 = _Cell(value_47)
        value_49 = local_t2p_l153_32630c5be0_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_50, True)
        value_52 = value_51
        value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_29, value_52, True)
        value_54 = not (value_53)
        value_55 = value_54
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
        return value_56
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_f2ec0f2d97 = False
def fn_packages_client_web_src_window_drag_reca_f2ec0f2d97(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3, local_t2p_l158_d72a5b5a82_4, local_t2p_l159_6525af1b89_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_f2ec0f2d97"
    if not _by_value:
        local_t2p_l154_d6377fcd0c_0 = local_t2p_l154_d6377fcd0c_0._value if not local_t2p_l154_d6377fcd0c_0._state else local_t2p_l154_d6377fcd0c_0.get()
        local_t2p_l155_a896252f35_1 = local_t2p_l155_a896252f35_1._value if not local_t2p_l155_a896252f35_1._state else local_t2p_l155_a896252f35_1.get()
        local_t2p_l156_cfe87aebb9_2 = local_t2p_l156_cfe87aebb9_2._value if not local_t2p_l156_cfe87aebb9_2._state else local_t2p_l156_cfe87aebb9_2.get()
        local_t2p_l157_50fb04dc1b_3 = local_t2p_l157_50fb04dc1b_3._value if not local_t2p_l157_50fb04dc1b_3._state else local_t2p_l157_50fb04dc1b_3.get()
        local_t2p_l159_6525af1b89_5 = local_t2p_l159_6525af1b89_5._value if not local_t2p_l159_6525af1b89_5._state else local_t2p_l159_6525af1b89_5.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_f2ec0f2d97, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_f2ec0f2d97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_f2ec0f2d97 = True
    try:
        value_7 = local_t2p_l154_d6377fcd0c_0
        value_8 = local_t2p_l155_a896252f35_1
        value_9 = local_t2p_l159_6525af1b89_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l156_cfe87aebb9_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l157_50fb04dc1b_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l159_6525af1b89_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_packages_client_web_src_window_drag_reca_708fb0754a(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_d4c35534e9 = False
def fn_packages_client_web_src_window_drag_reca_d4c35534e9(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3, local_t2p_l164_eedf7b2887_4, local_t2p_l165_e9f40e69ab_5, local_t2p_l166_17780fbaaa_6, local_t2p_l167_539316a31d_7, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_d4c35534e9"
    if not _by_value:
        local_t2p_l160_dba3228c45_0 = local_t2p_l160_dba3228c45_0._value if not local_t2p_l160_dba3228c45_0._state else local_t2p_l160_dba3228c45_0.get()
        local_t2p_l161_56399994a4_1 = local_t2p_l161_56399994a4_1._value if not local_t2p_l161_56399994a4_1._state else local_t2p_l161_56399994a4_1.get()
        local_t2p_l162_8080691cd2_2 = local_t2p_l162_8080691cd2_2._value if not local_t2p_l162_8080691cd2_2._state else local_t2p_l162_8080691cd2_2.get()
        local_t2p_l163_2b47db7f96_3 = local_t2p_l163_2b47db7f96_3._value if not local_t2p_l163_2b47db7f96_3._state else local_t2p_l163_2b47db7f96_3.get()
        local_t2p_l164_eedf7b2887_4 = local_t2p_l164_eedf7b2887_4._value if not local_t2p_l164_eedf7b2887_4._state else local_t2p_l164_eedf7b2887_4.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_d4c35534e9, unit_51fda80c043a, unit_5f09182f196e, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_d4c35534e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_d4c35534e9 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rows", False, True)
        local_t2p_l168_b0cb593167_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "next", False, True)
        local_t2p_l169_cfb1510321_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "moved", False, True)
        local_t2p_l170_ee05324780_13 = value_13
        value_15 = local_t2p_l160_dba3228c45_0
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "body", True)
        local_t2p_l171_a234491217_17 = value_17
        value_19 = local_t2p_l171_a234491217_17
        value_20 = "removeAttribute"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l172_329f1406cf_22 = value_22
        value_24 = local_t2p_l171_a234491217_17
        value_25 = local_t2p_l172_329f1406cf_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l173_06567c6827_26 = value_26
        value_28 = local_t2p_l173_06567c6827_26
        value_29 = local_t2p_l171_a234491217_17
        value_30 = local_t2p_l172_329f1406cf_22
        value_31 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_31, "RECALL_MARK", "RECALL_MARK", True)
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l174_40543aba3e_34 = _Cell(value_34)
        value_36 = local_t2p_l174_40543aba3e_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_37, True)
        value_39 = value_38
        value_40 = local_t2p_l168_b0cb593167_9
        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l175_9a4619eb6b_41 = value_41
        value_43 = local_t2p_l175_9a4619eb6b_41
        value_44 = "from"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l176_e12fe5541c_46 = value_46
        value_48 = local_t2p_l175_9a4619eb6b_41
        value_49 = local_t2p_l176_e12fe5541c_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l177_6943ff4e80_50 = value_50
        value_52 = local_t2p_l177_6943ff4e80_50
        value_53 = local_t2p_l175_9a4619eb6b_41
        value_54 = local_t2p_l176_e12fe5541c_46
        value_55 = local_t2p_l160_dba3228c45_0
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        local_t2p_l178_3fae759af4_56 = value_56
        value_58 = local_t2p_l178_3fae759af4_56
        value_59 = "querySelectorAll"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l179_3f91bb9e57_61 = value_61
        value_63 = local_t2p_l178_3fae759af4_56
        value_64 = local_t2p_l179_3f91bb9e57_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l180_1b5db7117d_65 = value_65
        value_67 = local_t2p_l180_1b5db7117d_65
        value_68 = local_t2p_l178_3fae759af4_56
        value_69 = local_t2p_l179_3f91bb9e57_61
        value_70 = state.global_packages_client_web_src_window_drag_reca_5218dbbd3f
        value_70 = value_70._value if not value_70._state else value_70.get()
        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_70, "ROW_SELECTOR", True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_72], 1)
        local_t2p_l181_d33c509333_73 = _Cell(value_73)
        value_75 = local_t2p_l181_d33c509333_73
        value_76 = value_75
        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_76, True)
        value_78 = value_77
        value_79 = _Cell(value_78)
        value_80 = _Vector([value_79], 1)
        local_t2p_l182_cadb927072_80 = _Cell(value_80)
        value_82 = local_t2p_l182_cadb927072_80
        value_83 = value_82
        value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_83, True)
        value_85 = value_84
        value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_85, True)
        value_87 = local_t2p_l164_eedf7b2887_4
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_90 = local_t2p_l168_b0cb593167_9
        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
        value_92 = _Cell(value_91)
        value_93 = _Vector([value_92], 1)
        local_t2p_l183_c8ce4b4dfb_93 = _Cell(value_93)
        value_95 = local_t2p_l183_c8ce4b4dfb_93
        value_96 = value_95
        value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_88, value_89, value_96, "watchBoxes", True, True)
        value_98 = local_t2p_l169_cfb1510321_11
        value_99 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_100 = local_t2p_l168_b0cb593167_9
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
        local_t2p_l184_b59a86a168_101 = value_101
        value_103 = local_t2p_l184_b59a86a168_101
        value_104 = "map"
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_103, value_105, True)
        local_t2p_l185_cf50a3ed13_106 = value_106
        value_108 = local_t2p_l184_b59a86a168_101
        value_109 = local_t2p_l185_cf50a3ed13_106
        value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_108, value_109, True)
        local_t2p_l186_9ff616a9ae_110 = value_110
        value_112 = local_t2p_l186_9ff616a9ae_110
        value_113 = local_t2p_l184_b59a86a168_101
        value_114 = local_t2p_l185_cf50a3ed13_106
        def value_115():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_window_drag_reca_449e0455f5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_115()
            return _Function(fn_packages_client_web_src_window_drag_reca_449e0455f5, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_449e0455f5), (state, ))
        value_116 = value_115()
        value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_116, True)
        value_118 = _Cell(value_117)
        value_119 = _Vector([value_118], 1)
        local_t2p_l187_a8ac76b31e_119 = _Cell(value_119)
        value_121 = local_t2p_l187_a8ac76b31e_119
        value_122 = value_121
        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_112, value_113, value_114, value_122, True)
        value_124 = value_123
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_125], 1)
        local_t2p_l188_42f5e9db0d_126 = _Cell(value_126)
        value_128 = local_t2p_l188_42f5e9db0d_126
        value_129 = value_128
        value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_99, value_129, True)
        value_131 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_130, True)
        value_132 = local_t2p_l170_ee05324780_13
        value_133 = local_t2p_l168_b0cb593167_9
        value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_134, "length", True)
        value_136 = local_t2p_l161_56399994a4_1
        value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
        value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "size", True)
        value_139 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_135, value_138, True)
        value_140 = not (value_139)
        value_141 = value_140
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
        local_t2p_l189_8a5c294126_142 = value_142
        value_144 = local_t2p_l189_8a5c294126_142
        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_144, True)
        if value_145:
            value_147 = local_t2p_l189_8a5c294126_142
            value_146 = value_147
        else:
            value_148 = local_t2p_l168_b0cb593167_9
            value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148, True)
            local_t2p_l190_f685e4f0ec_149 = value_149
            value_151 = local_t2p_l190_f685e4f0ec_149
            value_152 = "some"
            value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
            value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_151, value_153, True)
            local_t2p_l191_cb775d94fb_154 = value_154
            value_156 = local_t2p_l190_f685e4f0ec_149
            value_157 = local_t2p_l191_cb775d94fb_154
            value_158 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_156, value_157, True)
            local_t2p_l192_b4c235048b_158 = value_158
            value_160 = local_t2p_l192_b4c235048b_158
            value_161 = local_t2p_l190_f685e4f0ec_149
            value_162 = local_t2p_l191_cb775d94fb_154
            value_163 = local_t2p_l161_56399994a4_1
            value_164 = _Cell(value_163)
            value_165 = local_t2p_l169_cfb1510321_11
            value_166 = _Cell(value_165)
            def value_167(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return fn_packages_client_web_src_window_drag_reca_f2ec0f2d97(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_168 = capture0._value if not capture0._state else capture0.get()
                    value_169 = _Cell(value_168)
                    value_170 = capture1._value if not capture1._state else capture1.get()
                    value_171 = _Cell(value_170)
                    return value_167(value_169, value_171)
                return _Function(fn_packages_client_web_src_window_drag_reca_f2ec0f2d97, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_f2ec0f2d97), (state, capture0, capture1,))
            value_172 = value_167(value_164, value_166)
            value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_172, True)
            value_174 = _Cell(value_173)
            value_175 = _Vector([value_174], 1)
            local_t2p_l193_447a231ebb_175 = _Cell(value_175)
            value_177 = local_t2p_l193_447a231ebb_175
            value_178 = value_177
            value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_160, value_161, value_162, value_178, True)
            value_180 = value_179
            value_146 = value_180
        value_181 = value_146
        value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_181, True)
        value_183 = local_t2p_l169_cfb1510321_11
        value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183, True)
        local_t2p_l194_cfeac37c04_184 = value_184
        value_186 = local_t2p_l161_56399994a4_1
        value_187 = local_t2p_l194_cfeac37c04_184
        value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_186, value_187, True)
        value_189 = local_t2p_l194_cfeac37c04_184
        value_190 = value_189
        value_191 = value_190
        value_192 = local_t2p_l170_ee05324780_13
        value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192, True)
        value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_193, True)
        if value_194:
            value_195 = local_t2p_l160_dba3228c45_0
            value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195, True)
            value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_196, "body", True)
            local_t2p_l195_c327a541d6_197 = value_197
            value_199 = local_t2p_l195_c327a541d6_197
            value_200 = "setAttribute"
            value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
            value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_199, value_201, True)
            local_t2p_l196_c7afb23433_202 = value_202
            value_204 = local_t2p_l195_c327a541d6_197
            value_205 = local_t2p_l196_c7afb23433_202
            value_206 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_204, value_205, True)
            local_t2p_l197_205f8a75d2_206 = value_206
            value_208 = local_t2p_l197_205f8a75d2_206
            value_209 = local_t2p_l195_c327a541d6_197
            value_210 = local_t2p_l196_c7afb23433_202
            value_211 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
            value_211 = value_211._value if not value_211._state else value_211.get()
            value_212 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_211, "RECALL_MARK", "RECALL_MARK", True)
            value_213 = _Cell(value_212)
            value_214 = ""
            value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
            value_216 = _Cell(value_215)
            value_217 = _Vector([value_213, value_216], 2)
            local_t2p_l198_da5bf2b888_217 = _Cell(value_217)
            value_219 = local_t2p_l198_da5bf2b888_217
            value_220 = value_219
            value_221 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_208, value_209, value_210, value_220, True)
            value_222 = value_221
            value_223 = 0.0
            value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_223,))
            local_t2p_l199_7c77063e68_224 = value_224
            value_226 = local_t2p_l162_8080691cd2_2
            value_227 = local_t2p_l199_7c77063e68_224
            value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_226, value_227, True)
            value_229 = local_t2p_l199_7c77063e68_224
            value_230 = value_229
            value_231 = value_230
            value_232 = local_t2p_l163_2b47db7f96_3
            value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_235 = _Vector([], 0)
            local_t2p_l200_41909c15b8_235 = _Cell(value_235)
            value_237 = local_t2p_l200_41909c15b8_235
            value_238 = value_237
            value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_233, value_234, value_238, "schedule", True, True)
            value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_240
        else:
            pass
        value_241 = local_t2p_l162_8080691cd2_2
        value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241, True)
        value_243 = 0.0
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_243,))
        value_245 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_242, value_244, True)
        value_246 = value_245
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_246,))
        value_248 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_247, True)
        if value_248:
            value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_249
        else:
            pass
        value_250 = local_t2p_l162_8080691cd2_2
        value_251 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_250, "grace", True)
        local_t2p_l201_6cec617665_251 = value_251
        value_253 = local_t2p_l201_6cec617665_251
        value_254 = 1.0
        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_254,))
        value_256 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_253, value_255, True)
        local_t2p_l202_29620d5fd4_256 = value_256
        value_258 = local_t2p_l162_8080691cd2_2
        value_259 = local_t2p_l202_29620d5fd4_256
        value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_258, value_259, True)
        value_261 = local_t2p_l202_29620d5fd4_256
        value_262 = value_261
        value_263 = value_262
        value_264 = value_263
        value_265 = local_t2p_l163_2b47db7f96_3
        value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265, True)
        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_268 = _Vector([], 0)
        local_t2p_l203_4e0e49947a_268 = _Cell(value_268)
        value_270 = local_t2p_l203_4e0e49947a_268
        value_271 = value_270
        value_272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_266, value_267, value_271, "schedule", True, True)
        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_273
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_reca_869b976f05(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, local_t2p_l208_22c452a454_4, local_t2p_l209_724b6680cc_5, local_t2p_l210_0f00f135c2_6, local_t2p_l211_804722c2e7_7, local_t2p_l212_c44a312e45_8, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_869b976f05"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
        local_t2p_l206_5d7f623191_2 = local_t2p_l206_5d7f623191_2._value if not local_t2p_l206_5d7f623191_2._state else local_t2p_l206_5d7f623191_2.get()
        local_t2p_l207_f203ca8f52_3 = local_t2p_l207_f203ca8f52_3._value if not local_t2p_l207_f203ca8f52_3._state else local_t2p_l207_f203ca8f52_3.get()
        local_t2p_l208_22c452a454_4 = local_t2p_l208_22c452a454_4._value if not local_t2p_l208_22c452a454_4._state else local_t2p_l208_22c452a454_4.get()
        local_t2p_l209_724b6680cc_5 = local_t2p_l209_724b6680cc_5._value if not local_t2p_l209_724b6680cc_5._state else local_t2p_l209_724b6680cc_5.get()
        local_t2p_l210_0f00f135c2_6 = local_t2p_l210_0f00f135c2_6._value if not local_t2p_l210_0f00f135c2_6._state else local_t2p_l210_0f00f135c2_6.get()
        local_t2p_l212_c44a312e45_8 = local_t2p_l212_c44a312e45_8._value if not local_t2p_l212_c44a312e45_8._state else local_t2p_l212_c44a312e45_8.get()
    try:
        value_10 = local_t2p_l204_5d2babe075_0
        value_11 = local_t2p_l205_1523613f66_1
        value_12 = local_t2p_l206_5d7f623191_2
        value_13 = local_t2p_l207_f203ca8f52_3
        value_14 = local_t2p_l208_22c452a454_4
        value_15 = local_t2p_l212_c44a312e45_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l209_724b6680cc_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l210_0f00f135c2_6
        value_20 = _Cell(value_19)
        value_21 = fn_packages_client_web_src_window_drag_reca_d4c35534e9(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_b4bd392826 = False
def fn_packages_client_web_src_window_drag_reca_b4bd392826(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3, local_t2p_l217_b4ca42f6f8_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_b4bd392826"
    if not _by_value:
        local_t2p_l213_82c75efeee_0 = local_t2p_l213_82c75efeee_0._value if not local_t2p_l213_82c75efeee_0._state else local_t2p_l213_82c75efeee_0.get()
        local_t2p_l214_0cab2ba1c0_1 = local_t2p_l214_0cab2ba1c0_1._value if not local_t2p_l214_0cab2ba1c0_1._state else local_t2p_l214_0cab2ba1c0_1.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_b4bd392826, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_b4bd392826:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_b4bd392826 = True
    try:
        value_6 = state.global_packages_client_web_src_window_drag_reca_65846aa729
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "GRACE_FRAMES", True)
        local_t2p_l218_d0778f7314_7 = value_7
        value_9 = local_t2p_l213_82c75efeee_0
        value_10 = local_t2p_l218_d0778f7314_7
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_10, True)
        value_12 = local_t2p_l218_d0778f7314_7
        value_13 = value_12
        value_14 = value_13
        value_15 = local_t2p_l214_0cab2ba1c0_1
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = _Vector([], 0)
        local_t2p_l219_02df5149c4_18 = _Cell(value_18)
        value_20 = local_t2p_l219_02df5149c4_18
        value_21 = value_20
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_16, value_17, value_21, "schedule", True, True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_reca_015b93750b(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, local_t2p_l224_cf6aece5de_4, local_t2p_l225_a8efe57cb0_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_015b93750b"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
        local_t2p_l221_d6c300ab65_1 = local_t2p_l221_d6c300ab65_1._value if not local_t2p_l221_d6c300ab65_1._state else local_t2p_l221_d6c300ab65_1.get()
        local_t2p_l222_6f0d581dde_2 = local_t2p_l222_6f0d581dde_2._value if not local_t2p_l222_6f0d581dde_2._state else local_t2p_l222_6f0d581dde_2.get()
        local_t2p_l223_5ab93ccfa9_3 = local_t2p_l223_5ab93ccfa9_3._value if not local_t2p_l223_5ab93ccfa9_3._state else local_t2p_l223_5ab93ccfa9_3.get()
        local_t2p_l225_a8efe57cb0_5 = local_t2p_l225_a8efe57cb0_5._value if not local_t2p_l225_a8efe57cb0_5._state else local_t2p_l225_a8efe57cb0_5.get()
    try:
        value_7 = local_t2p_l220_e44eb8cb0e_0
        value_8 = local_t2p_l221_d6c300ab65_1
        value_9 = local_t2p_l225_a8efe57cb0_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l222_6f0d581dde_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l223_5ab93ccfa9_3
        value_14 = _Cell(value_13)
        value_15 = fn_packages_client_web_src_window_drag_reca_b4bd392826(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_3c5c2ef554 = False
def fn_packages_client_web_src_window_drag_reca_3c5c2ef554(state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, local_t2p_l229_5aaa784563_3, local_t2p_l230_8e22a7c75d_4, local_t2p_l231_a364d5672e_5, local_t2p_l232_30d45adcf1_6, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_3c5c2ef554"
    if not _by_value:
        local_t2p_l226_6c9e9c148d_0 = local_t2p_l226_6c9e9c148d_0._value if not local_t2p_l226_6c9e9c148d_0._state else local_t2p_l226_6c9e9c148d_0.get()
        local_t2p_l227_2d4d13c241_1 = local_t2p_l227_2d4d13c241_1._value if not local_t2p_l227_2d4d13c241_1._state else local_t2p_l227_2d4d13c241_1.get()
        local_t2p_l228_6a7fb1bc94_2 = local_t2p_l228_6a7fb1bc94_2._value if not local_t2p_l228_6a7fb1bc94_2._state else local_t2p_l228_6a7fb1bc94_2.get()
        local_t2p_l229_5aaa784563_3 = local_t2p_l229_5aaa784563_3._value if not local_t2p_l229_5aaa784563_3._state else local_t2p_l229_5aaa784563_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_3c5c2ef554, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_3c5c2ef554:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_3c5c2ef554 = True
    try:
        value_8 = False
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        local_t2p_l233_e0ea624ee3_9 = value_9
        value_11 = local_t2p_l226_6c9e9c148d_0
        value_12 = local_t2p_l233_e0ea624ee3_9
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_12, True)
        value_14 = local_t2p_l233_e0ea624ee3_9
        value_15 = value_14
        value_16 = value_15
        value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l234_99f8724dff_17 = value_17
        value_19 = local_t2p_l228_6a7fb1bc94_2
        value_20 = local_t2p_l234_99f8724dff_17
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_20, True)
        value_22 = local_t2p_l234_99f8724dff_17
        value_23 = value_22
        value_24 = value_23
        value_25 = local_t2p_l227_2d4d13c241_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_28
        else:
            pass
        value_29 = local_t2p_l229_5aaa784563_3
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_32 = _Vector([], 0)
        local_t2p_l235_26c22d455c_32 = _Cell(value_32)
        value_34 = local_t2p_l235_26c22d455c_32
        value_35 = value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_30, value_31, value_35, "measure", True, True)
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_37
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_reca_174c451f59(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2, local_t2p_l239_4a1fc9c484_3, local_t2p_l240_b2de68daa3_4, local_t2p_l241_ea025e53d8_5, local_t2p_l242_b6edf2537f_6, local_t2p_l243_ca8ea9adc4_7, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_174c451f59"
    if not _by_value:
        local_t2p_l236_fe30b3e5b5_0 = local_t2p_l236_fe30b3e5b5_0._value if not local_t2p_l236_fe30b3e5b5_0._state else local_t2p_l236_fe30b3e5b5_0.get()
        local_t2p_l237_c486ecb3d7_1 = local_t2p_l237_c486ecb3d7_1._value if not local_t2p_l237_c486ecb3d7_1._state else local_t2p_l237_c486ecb3d7_1.get()
        local_t2p_l238_82cc8a8f4f_2 = local_t2p_l238_82cc8a8f4f_2._value if not local_t2p_l238_82cc8a8f4f_2._state else local_t2p_l238_82cc8a8f4f_2.get()
        local_t2p_l239_4a1fc9c484_3 = local_t2p_l239_4a1fc9c484_3._value if not local_t2p_l239_4a1fc9c484_3._state else local_t2p_l239_4a1fc9c484_3.get()
        local_t2p_l240_b2de68daa3_4 = local_t2p_l240_b2de68daa3_4._value if not local_t2p_l240_b2de68daa3_4._state else local_t2p_l240_b2de68daa3_4.get()
        local_t2p_l241_ea025e53d8_5 = local_t2p_l241_ea025e53d8_5._value if not local_t2p_l241_ea025e53d8_5._state else local_t2p_l241_ea025e53d8_5.get()
        local_t2p_l243_ca8ea9adc4_7 = local_t2p_l243_ca8ea9adc4_7._value if not local_t2p_l243_ca8ea9adc4_7._state else local_t2p_l243_ca8ea9adc4_7.get()
    try:
        value_9 = local_t2p_l236_fe30b3e5b5_0
        value_10 = local_t2p_l237_c486ecb3d7_1
        value_11 = local_t2p_l238_82cc8a8f4f_2
        value_12 = local_t2p_l239_4a1fc9c484_3
        value_13 = local_t2p_l243_ca8ea9adc4_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l240_b2de68daa3_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l241_ea025e53d8_5
        value_18 = _Cell(value_17)
        value_19 = fn_packages_client_web_src_window_drag_reca_3c5c2ef554(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_60eb279291 = False
def fn_packages_client_web_src_window_drag_reca_60eb279291(state, local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3, local_t2p_l248_babe08786a_4, local_t2p_l249_fdaedc4341_5, local_t2p_l250_56655f14ae_6, local_t2p_l251_ee109d0e5e_7, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_60eb279291"
    if not _by_value:
        local_t2p_l244_a1c0e986e2_0 = local_t2p_l244_a1c0e986e2_0._value if not local_t2p_l244_a1c0e986e2_0._state else local_t2p_l244_a1c0e986e2_0.get()
        local_t2p_l245_2dbae27358_1 = local_t2p_l245_2dbae27358_1._value if not local_t2p_l245_2dbae27358_1._state else local_t2p_l245_2dbae27358_1.get()
        local_t2p_l246_0cb76d6b74_2 = local_t2p_l246_0cb76d6b74_2._value if not local_t2p_l246_0cb76d6b74_2._state else local_t2p_l246_0cb76d6b74_2.get()
        local_t2p_l247_8ba40fafca_3 = local_t2p_l247_8ba40fafca_3._value if not local_t2p_l247_8ba40fafca_3._state else local_t2p_l247_8ba40fafca_3.get()
        local_t2p_l248_babe08786a_4 = local_t2p_l248_babe08786a_4._value if not local_t2p_l248_babe08786a_4._state else local_t2p_l248_babe08786a_4.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_60eb279291, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_60eb279291:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_60eb279291 = True
    try:
        value_9 = local_t2p_l245_2dbae27358_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_12
        else:
            pass
        value_13 = True
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l252_8ef0626be3_14 = value_14
        value_16 = local_t2p_l245_2dbae27358_1
        value_17 = local_t2p_l252_8ef0626be3_14
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_17, True)
        value_19 = local_t2p_l252_8ef0626be3_14
        value_20 = value_19
        value_21 = value_20
        value_22 = local_t2p_l244_a1c0e986e2_0
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = local_t2p_l245_2dbae27358_1
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l246_0cb76d6b74_2
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l247_8ba40fafca_3
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l248_babe08786a_4
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return fn_packages_client_web_src_window_drag_reca_174c451f59(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _Cell(value_36)
                value_38 = capture2._value if not capture2._state else capture2.get()
                value_39 = _Cell(value_38)
                value_40 = capture3._value if not capture3._state else capture3.get()
                value_41 = _Cell(value_40)
                return value_33(value_35, value_37, value_39, value_41)
            return _Function(fn_packages_client_web_src_window_drag_reca_174c451f59, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_174c451f59), (state, capture0, capture1, capture2, capture3,))
        value_42 = value_33(value_26, value_28, value_30, value_32)
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_42, True)
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l253_976a7ba71d_45 = _Cell(value_45)
        value_47 = local_t2p_l253_976a7ba71d_45
        value_48 = value_47
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_48, "scheduleFrame", True, True)
        local_t2p_l254_9eb1c5a67d_49 = value_49
        value_51 = local_t2p_l247_8ba40fafca_3
        value_52 = local_t2p_l254_9eb1c5a67d_49
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_51, value_52, True)
        value_54 = local_t2p_l254_9eb1c5a67d_49
        value_55 = value_54
        value_56 = value_55
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_57
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_reca_8dec3db02f(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, local_t2p_l258_e93f55970c_3, local_t2p_l259_a965fa378c_4, local_t2p_l260_14554628c3_5, local_t2p_l261_2cf8e99793_6, local_t2p_l262_1a84a42345_7, local_t2p_l263_8a9df07565_8, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_8dec3db02f"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
        local_t2p_l256_f6bd75e590_1 = local_t2p_l256_f6bd75e590_1._value if not local_t2p_l256_f6bd75e590_1._state else local_t2p_l256_f6bd75e590_1.get()
        local_t2p_l257_5f50f1db47_2 = local_t2p_l257_5f50f1db47_2._value if not local_t2p_l257_5f50f1db47_2._state else local_t2p_l257_5f50f1db47_2.get()
        local_t2p_l258_e93f55970c_3 = local_t2p_l258_e93f55970c_3._value if not local_t2p_l258_e93f55970c_3._state else local_t2p_l258_e93f55970c_3.get()
        local_t2p_l259_a965fa378c_4 = local_t2p_l259_a965fa378c_4._value if not local_t2p_l259_a965fa378c_4._state else local_t2p_l259_a965fa378c_4.get()
        local_t2p_l260_14554628c3_5 = local_t2p_l260_14554628c3_5._value if not local_t2p_l260_14554628c3_5._state else local_t2p_l260_14554628c3_5.get()
        local_t2p_l261_2cf8e99793_6 = local_t2p_l261_2cf8e99793_6._value if not local_t2p_l261_2cf8e99793_6._state else local_t2p_l261_2cf8e99793_6.get()
        local_t2p_l263_8a9df07565_8 = local_t2p_l263_8a9df07565_8._value if not local_t2p_l263_8a9df07565_8._state else local_t2p_l263_8a9df07565_8.get()
    try:
        value_10 = local_t2p_l255_f3b5395029_0
        value_11 = local_t2p_l256_f6bd75e590_1
        value_12 = local_t2p_l257_5f50f1db47_2
        value_13 = local_t2p_l258_e93f55970c_3
        value_14 = local_t2p_l259_a965fa378c_4
        value_15 = local_t2p_l263_8a9df07565_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l260_14554628c3_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l261_2cf8e99793_6
        value_20 = _Cell(value_19)
        value_21 = fn_packages_client_web_src_window_drag_reca_60eb279291(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_c1f2f4cbaa = False
def fn_packages_client_web_src_window_drag_reca_c1f2f4cbaa(state, local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l267_652bd99482_3, local_t2p_l268_7121389634_4, local_t2p_l269_2fffba3d24_5, local_t2p_l270_e75ef8568a_6, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_c1f2f4cbaa"
    if not _by_value:
        local_t2p_l264_f5e4a8caf5_0 = local_t2p_l264_f5e4a8caf5_0._value if not local_t2p_l264_f5e4a8caf5_0._state else local_t2p_l264_f5e4a8caf5_0.get()
        local_t2p_l265_b22032509d_1 = local_t2p_l265_b22032509d_1._value if not local_t2p_l265_b22032509d_1._state else local_t2p_l265_b22032509d_1.get()
        local_t2p_l266_fee92970db_2 = local_t2p_l266_fee92970db_2._value if not local_t2p_l266_fee92970db_2._state else local_t2p_l266_fee92970db_2.get()
        local_t2p_l270_e75ef8568a_6 = local_t2p_l270_e75ef8568a_6._value if not local_t2p_l270_e75ef8568a_6._state else local_t2p_l270_e75ef8568a_6.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_c1f2f4cbaa, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_packages_client_web_src_window_drag_reca_c1f2f4cbaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_packages_client_web_src_window_drag_reca_c1f2f4cbaa = True
    try:
        value_8 = local_t2p_l265_b22032509d_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_9, True)
        local_t2p_l271_bf8de92c10_10 = value_10
        value_12 = local_t2p_l271_bf8de92c10_10
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_12, 0.0, True)
        local_t2p_l272_de3e04135b_13 = value_13
        value_15 = None
        try:
            try:
                while True:
                    value_17 = local_t2p_l272_de3e04135b_13
                    value_18 = value_17 >= 0.0
                    value_19 = value_18
                    if not value_19:
                        break
                    try:
                        def value_20():
                            nonlocal local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l270_e75ef8568a_6, local_t2p_l272_de3e04135b_13
                            value_21 = local_t2p_l271_bf8de92c10_10
                            value_22 = local_t2p_l272_de3e04135b_13
                            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_21, value_22, True)
                            value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_23, True)
                            local_t2p_l273_599ca134c8_24 = value_24
                            local_t2p_l274_814c01004e_25 = _Cell(None, False)
                            value_27 = None
                            try:
                                try:
                                    value_29 = local_t2p_l273_599ca134c8_24
                                    value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_29, 0.0, True)
                                    local_t2p_l274_814c01004e_25._value = value_30
                                    local_t2p_l274_814c01004e_25._state = 0
                                except _Thrown as value_28:
                                    if value_28.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l275_13f950b6f8_30 = _Cell(value_28.value)
                                        value_32 = None
                                        try:
                                            try:
                                                def value_34():
                                                    nonlocal local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l270_e75ef8568a_6, local_t2p_l272_de3e04135b_13
                                                    value_35 = None
                                                    try:
                                                        try:
                                                            value_37 = local_t2p_l273_599ca134c8_24
                                                            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_37, True)
                                                        except _Thrown as value_36:
                                                            if value_36.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l276_55f02fefb6_38 = _Cell(value_36.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_36:
                                                        value_35 = value_36
                                                    if not isinstance(value_35, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_35):
                                                                pass
                                                        except BaseException as value_36:
                                                            value_35 = value_36
                                                    if value_35 is not None:
                                                        raise value_35
                                                value_34()
                                            except _Thrown as value_33:
                                                if value_33.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l277_0aa4415d08_39 = _Cell(value_33.value)
                                                else:
                                                    raise
                                        except BaseException as value_33:
                                            value_32 = value_33
                                        if not isinstance(value_32, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_32):
                                                    pass
                                            except BaseException as value_33:
                                                value_32 = value_33
                                        if value_32 is not None:
                                            raise value_32
                                        value_41 = local_t2p_l275_13f950b6f8_30._value if not local_t2p_l275_13f950b6f8_30._state else local_t2p_l275_13f950b6f8_30.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_41, True)
                                    else:
                                        raise
                            except BaseException as value_28:
                                value_27 = value_28
                            if not isinstance(value_27, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_27):
                                        pass
                                except BaseException as value_28:
                                    value_27 = value_28
                            if value_27 is not None:
                                raise value_27
                            value_42 = local_t2p_l274_814c01004e_25._value if not local_t2p_l274_814c01004e_25._state else local_t2p_l274_814c01004e_25.get()
                            value_43 = value_42
                            local_t2p_l278_ed361bf816_43 = value_43
                            local_t2p_l279_6d31a1df08_44 = _Cell(None, False)
                            value_46 = None
                            try:
                                try:
                                    value_48 = local_t2p_l273_599ca134c8_24
                                    value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_48, 1.0, True)
                                    local_t2p_l279_6d31a1df08_44._value = value_49
                                    local_t2p_l279_6d31a1df08_44._state = 0
                                except _Thrown as value_47:
                                    if value_47.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l280_ccb2842d97_49 = _Cell(value_47.value)
                                        value_51 = None
                                        try:
                                            try:
                                                def value_53():
                                                    nonlocal local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l270_e75ef8568a_6, local_t2p_l272_de3e04135b_13
                                                    value_54 = None
                                                    try:
                                                        try:
                                                            value_56 = local_t2p_l273_599ca134c8_24
                                                            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_56, True)
                                                        except _Thrown as value_55:
                                                            if value_55.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l281_864fd093f5_57 = _Cell(value_55.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_55:
                                                        value_54 = value_55
                                                    if not isinstance(value_54, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_54):
                                                                pass
                                                        except BaseException as value_55:
                                                            value_54 = value_55
                                                    if value_54 is not None:
                                                        raise value_54
                                                value_53()
                                            except _Thrown as value_52:
                                                if value_52.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l282_eccd916f33_58 = _Cell(value_52.value)
                                                else:
                                                    raise
                                        except BaseException as value_52:
                                            value_51 = value_52
                                        if not isinstance(value_51, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_51):
                                                    pass
                                            except BaseException as value_52:
                                                value_51 = value_52
                                        if value_51 is not None:
                                            raise value_51
                                        value_60 = local_t2p_l280_ccb2842d97_49._value if not local_t2p_l280_ccb2842d97_49._state else local_t2p_l280_ccb2842d97_49.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_60, True)
                                    else:
                                        raise
                            except BaseException as value_47:
                                value_46 = value_47
                            if not isinstance(value_46, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_46):
                                        pass
                                except BaseException as value_47:
                                    value_46 = value_47
                            if value_46 is not None:
                                raise value_46
                            value_61 = local_t2p_l279_6d31a1df08_44._value if not local_t2p_l279_6d31a1df08_44._state else local_t2p_l279_6d31a1df08_44.get()
                            value_62 = value_61
                            local_t2p_l283_a60f7df81f_62 = value_62
                            value_64 = local_t2p_l273_599ca134c8_24
                            value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_64, 2.0, True)
                            value_66 = local_t2p_l270_e75ef8568a_6
                            local_t2p_l284_dfa7d30a39_66 = value_66
                            value_68 = local_t2p_l284_dfa7d30a39_66
                            value_69 = "includes"
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_68, value_70, True)
                            local_t2p_l285_2425caa580_71 = value_71
                            value_73 = local_t2p_l284_dfa7d30a39_66
                            value_74 = local_t2p_l285_2425caa580_71
                            value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_73, value_74, True)
                            local_t2p_l286_8dc26dbca8_75 = value_75
                            value_77 = local_t2p_l286_8dc26dbca8_75
                            value_78 = local_t2p_l284_dfa7d30a39_66
                            value_79 = local_t2p_l285_2425caa580_71
                            value_80 = local_t2p_l278_ed361bf816_43
                            value_81 = _Cell(value_80)
                            value_82 = _Vector([value_81], 1)
                            local_t2p_l287_01dde00aec_82 = _Cell(value_82)
                            value_84 = local_t2p_l287_01dde00aec_82
                            value_85 = value_84
                            value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_77, value_78, value_79, value_85, True)
                            value_87 = value_86
                            value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87, True)
                            if value_88:
                                raise _Continue()
                            else:
                                pass
                            value_89 = local_t2p_l283_a60f7df81f_62
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_91 = _Vector([], 0)
                            local_t2p_l288_8122bdc4d3_91 = _Cell(value_91)
                            value_93 = local_t2p_l288_8122bdc4d3_91
                            value_94 = value_93
                            value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_89, value_90, value_94, "dispose", True, True)
                            value_96 = local_t2p_l265_b22032509d_1
                            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
                            local_t2p_l289_4cb4af9464_97 = value_97
                            value_99 = local_t2p_l289_4cb4af9464_97
                            value_100 = "delete"
                            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                            value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_99, value_101, True)
                            local_t2p_l290_3751000242_102 = value_102
                            value_104 = local_t2p_l289_4cb4af9464_97
                            value_105 = local_t2p_l290_3751000242_102
                            value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_104, value_105, True)
                            local_t2p_l291_5809a249c8_106 = value_106
                            value_108 = local_t2p_l291_5809a249c8_106
                            value_109 = local_t2p_l289_4cb4af9464_97
                            value_110 = local_t2p_l290_3751000242_102
                            value_111 = local_t2p_l278_ed361bf816_43
                            value_112 = _Cell(value_111)
                            value_113 = _Vector([value_112], 1)
                            local_t2p_l292_88a9b18506_113 = _Cell(value_113)
                            value_115 = local_t2p_l292_88a9b18506_113
                            value_116 = value_115
                            value_117 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_108, value_109, value_110, value_116, True)
                            value_118 = value_117
                        value_20()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_119():
                            nonlocal local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l270_e75ef8568a_6, local_t2p_l272_de3e04135b_13
                            value_120 = local_t2p_l271_bf8de92c10_10
                            value_121 = local_t2p_l272_de3e04135b_13
                            value_122 = value_121 + 1.0
                            value_123 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_120, value_122, True)
                            local_t2p_l272_de3e04135b_13 = value_123
                        value_119()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_16:
                if value_16.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l293_f687b2b006_123 = _Cell(value_16.value)
                    value_125 = None
                    try:
                        try:
                            def value_127():
                                nonlocal local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l270_e75ef8568a_6, local_t2p_l272_de3e04135b_13
                                value_128 = local_t2p_l271_bf8de92c10_10
                                value_129 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_128, True)
                            value_127()
                        except _Thrown as value_126:
                            if value_126.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l294_45012bf809_129 = _Cell(value_126.value)
                            else:
                                raise
                    except BaseException as value_126:
                        value_125 = value_126
                    if not isinstance(value_125, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_125):
                                pass
                        except BaseException as value_126:
                            value_125 = value_126
                    if value_125 is not None:
                        raise value_125
                    value_131 = local_t2p_l293_f687b2b006_123._value if not local_t2p_l293_f687b2b006_123._state else local_t2p_l293_f687b2b006_123.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_131, True)
                else:
                    raise
        except BaseException as value_16:
            value_15 = value_16
        if not isinstance(value_15, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_15):
                    value_132 = local_t2p_l271_bf8de92c10_10
                    value_133 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_132, True)
            except BaseException as value_16:
                value_15 = value_16
        if value_15 is not None:
            raise value_15
        value_134 = local_t2p_l270_e75ef8568a_6
        value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_134, True)
        local_t2p_l295_2000fa4f39_135 = value_135
        value_137 = local_t2p_l295_2000fa4f39_135
        value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_137, 0.0, True)
        local_t2p_l296_e9b6d1fa5b_138 = value_138
        value_140 = None
        try:
            try:
                while True:
                    value_142 = local_t2p_l296_e9b6d1fa5b_138
                    value_143 = value_142 >= 0.0
                    value_144 = value_143
                    if not value_144:
                        break
                    try:
                        def value_145():
                            nonlocal local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l270_e75ef8568a_6, local_t2p_l296_e9b6d1fa5b_138
                            value_146 = local_t2p_l295_2000fa4f39_135
                            value_147 = local_t2p_l296_e9b6d1fa5b_138
                            value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_146, value_147, True)
                            local_t2p_l297_2848b409cc_148 = value_148
                            value_150 = local_t2p_l265_b22032509d_1
                            value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
                            local_t2p_l298_485020c907_151 = value_151
                            value_153 = local_t2p_l298_485020c907_151
                            value_154 = "has"
                            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                            value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_153, value_155, True)
                            local_t2p_l299_75376850f1_156 = value_156
                            value_158 = local_t2p_l298_485020c907_151
                            value_159 = local_t2p_l299_75376850f1_156
                            value_160 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_158, value_159, True)
                            local_t2p_l300_5837fcac6d_160 = value_160
                            value_162 = local_t2p_l300_5837fcac6d_160
                            value_163 = local_t2p_l298_485020c907_151
                            value_164 = local_t2p_l299_75376850f1_156
                            value_165 = local_t2p_l297_2848b409cc_148
                            value_166 = _Cell(value_165)
                            value_167 = _Vector([value_166], 1)
                            local_t2p_l301_ffbfeb1fe0_167 = _Cell(value_167)
                            value_169 = local_t2p_l301_ffbfeb1fe0_167
                            value_170 = value_169
                            value_171 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_162, value_163, value_164, value_170, True)
                            value_172 = value_171
                            value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_172, True)
                            if value_173:
                                raise _Continue()
                            else:
                                pass
                            value_174 = local_t2p_l265_b22032509d_1
                            value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174, True)
                            local_t2p_l302_10e8864d93_175 = value_175
                            value_177 = local_t2p_l302_10e8864d93_175
                            value_178 = "set"
                            value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                            value_180 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_177, value_179, True)
                            local_t2p_l303_3e82642130_180 = value_180
                            value_182 = local_t2p_l302_10e8864d93_175
                            value_183 = local_t2p_l303_3e82642130_180
                            value_184 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_182, value_183, True)
                            local_t2p_l304_f7bf752b09_184 = value_184
                            value_186 = local_t2p_l304_f7bf752b09_184
                            value_187 = local_t2p_l302_10e8864d93_175
                            value_188 = local_t2p_l303_3e82642130_180
                            value_189 = local_t2p_l297_2848b409cc_148
                            value_190 = _Cell(value_189)
                            value_191 = local_t2p_l264_f5e4a8caf5_0
                            value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191, True)
                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_194 = local_t2p_l297_2848b409cc_148
                            value_195 = _Cell(value_194)
                            value_196 = local_t2p_l266_fee92970db_2
                            value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196, True)
                            value_198 = _Cell(value_197)
                            value_199 = _Vector([value_195, value_198], 2)
                            local_t2p_l305_b60955803d_199 = _Cell(value_199)
                            value_201 = local_t2p_l305_b60955803d_199
                            value_202 = value_201
                            value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_192, value_193, value_202, "watchBox", True, True)
                            value_204 = _Cell(value_203)
                            value_205 = _Vector([value_190, value_204], 2)
                            local_t2p_l306_e215249c92_205 = _Cell(value_205)
                            value_207 = local_t2p_l306_e215249c92_205
                            value_208 = value_207
                            value_209 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_186, value_187, value_188, value_208, True)
                            value_210 = value_209
                        value_145()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_211():
                            nonlocal local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l270_e75ef8568a_6, local_t2p_l296_e9b6d1fa5b_138
                            value_212 = local_t2p_l295_2000fa4f39_135
                            value_213 = local_t2p_l296_e9b6d1fa5b_138
                            value_214 = value_213 + 1.0
                            value_215 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_212, value_214, True)
                            local_t2p_l296_e9b6d1fa5b_138 = value_215
                        value_211()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_141:
                if value_141.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l307_165bfd6498_215 = _Cell(value_141.value)
                    value_217 = None
                    try:
                        try:
                            def value_219():
                                nonlocal local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l270_e75ef8568a_6, local_t2p_l296_e9b6d1fa5b_138
                                value_220 = local_t2p_l295_2000fa4f39_135
                                value_221 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_220, True)
                            value_219()
                        except _Thrown as value_218:
                            if value_218.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l308_3e54626ab3_221 = _Cell(value_218.value)
                            else:
                                raise
                    except BaseException as value_218:
                        value_217 = value_218
                    if not isinstance(value_217, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_217):
                                pass
                        except BaseException as value_218:
                            value_217 = value_218
                    if value_217 is not None:
                        raise value_217
                    value_223 = local_t2p_l307_165bfd6498_215._value if not local_t2p_l307_165bfd6498_215._state else local_t2p_l307_165bfd6498_215.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_223, True)
                else:
                    raise
        except BaseException as value_141:
            value_140 = value_141
        if not isinstance(value_140, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_140):
                    value_224 = local_t2p_l295_2000fa4f39_135
                    value_225 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_224, True)
            except BaseException as value_141:
                value_140 = value_141
        if value_140 is not None:
            raise value_140
        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_226)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_183b78432d = False
def fn_packages_client_web_src_window_drag_reca_183b78432d(state, local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, local_t2p_l311_53ad2dc0e0_2, local_t2p_l312_ab6f8b126c_3, local_t2p_l313_f74b5ddcdd_4, local_t2p_l314_1c638b37ab_5, local_t2p_l315_124c45f2b1_6, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_183b78432d"
    if not _by_value:
        local_t2p_l309_1a90556cb8_0 = local_t2p_l309_1a90556cb8_0._value if not local_t2p_l309_1a90556cb8_0._state else local_t2p_l309_1a90556cb8_0.get()
        local_t2p_l310_3975a271aa_1 = local_t2p_l310_3975a271aa_1._value if not local_t2p_l310_3975a271aa_1._state else local_t2p_l310_3975a271aa_1.get()
        local_t2p_l311_53ad2dc0e0_2 = local_t2p_l311_53ad2dc0e0_2._value if not local_t2p_l311_53ad2dc0e0_2._state else local_t2p_l311_53ad2dc0e0_2.get()
        local_t2p_l312_ab6f8b126c_3 = local_t2p_l312_ab6f8b126c_3._value if not local_t2p_l312_ab6f8b126c_3._state else local_t2p_l312_ab6f8b126c_3.get()
        local_t2p_l313_f74b5ddcdd_4 = local_t2p_l313_f74b5ddcdd_4._value if not local_t2p_l313_f74b5ddcdd_4._state else local_t2p_l313_f74b5ddcdd_4.get()
        local_t2p_l315_124c45f2b1_6 = local_t2p_l315_124c45f2b1_6._value if not local_t2p_l315_124c45f2b1_6._state else local_t2p_l315_124c45f2b1_6.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_183b78432d, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_183b78432d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_183b78432d = True
    try:
        value_8 = local_t2p_l309_1a90556cb8_0
        value_9 = local_t2p_l310_3975a271aa_1
        value_10 = local_t2p_l311_53ad2dc0e0_2
        value_11 = local_t2p_l315_124c45f2b1_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l312_ab6f8b126c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l313_f74b5ddcdd_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l315_124c45f2b1_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = fn_packages_client_web_src_window_drag_reca_c1f2f4cbaa(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_64b3153062 = False
def fn_packages_client_web_src_window_drag_reca_64b3153062(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2, local_t2p_l319_55f9447d0a_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_64b3153062"
    if not _by_value:
        local_t2p_l319_55f9447d0a_3 = local_t2p_l319_55f9447d0a_3._value if not local_t2p_l319_55f9447d0a_3._state else local_t2p_l319_55f9447d0a_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_64b3153062, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_64b3153062:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_64b3153062 = True
    try:
        value_5 = local_t2p_l319_55f9447d0a_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Element", True, True)
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = False
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            return value_16
        else:
            pass
        value_17 = local_t2p_l319_55f9447d0a_3
        local_t2p_l320_011cf9de93_17 = value_17
        value_19 = local_t2p_l320_011cf9de93_17
        value_20 = "closest"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l321_fbd27d887b_22 = value_22
        value_24 = local_t2p_l320_011cf9de93_17
        value_25 = local_t2p_l321_fbd27d887b_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l322_de35ee4485_26 = value_26
        value_28 = local_t2p_l322_de35ee4485_26
        value_29 = local_t2p_l320_011cf9de93_17
        value_30 = local_t2p_l321_fbd27d887b_22
        value_31 = state.global_packages_client_web_src_window_drag_reca_5218dbbd3f
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_31, "ROW_SELECTOR", True)
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l323_ed570822ba_34 = _Cell(value_34)
        value_36 = local_t2p_l323_ed570822ba_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_37, True)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_39, value_40, True)
        value_42 = not (value_41)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        local_t2p_l324_b4cf9a5979_44 = value_44
        value_46 = local_t2p_l324_b4cf9a5979_44
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_49 = local_t2p_l324_b4cf9a5979_44
            value_48 = value_49
        else:
            value_50 = local_t2p_l319_55f9447d0a_3
            local_t2p_l325_70cef00322_50 = value_50
            value_52 = local_t2p_l325_70cef00322_50
            value_53 = "querySelector"
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
            value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
            local_t2p_l326_c078a6d1d4_55 = value_55
            value_57 = local_t2p_l325_70cef00322_50
            value_58 = local_t2p_l326_c078a6d1d4_55
            value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
            local_t2p_l327_e6eb69a503_59 = value_59
            value_61 = local_t2p_l327_e6eb69a503_59
            value_62 = local_t2p_l325_70cef00322_50
            value_63 = local_t2p_l326_c078a6d1d4_55
            value_64 = state.global_packages_client_web_src_window_drag_reca_5218dbbd3f
            value_64 = value_64._value if not value_64._state else value_64.get()
            value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_64, "ROW_SELECTOR", True)
            value_66 = _Cell(value_65)
            value_67 = _Vector([value_66], 1)
            local_t2p_l328_670452ffce_67 = _Cell(value_67)
            value_69 = local_t2p_l328_670452ffce_67
            value_70 = value_69
            value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_70, True)
            value_72 = value_71
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_72, value_73, True)
            value_75 = not (value_74)
            value_76 = value_75
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
            value_48 = value_77
        value_78 = value_48
        return value_78
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_79
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_5c029d59aa = False
def fn_packages_client_web_src_window_drag_reca_5c029d59aa(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_5c029d59aa"
    if not _by_value:
        local_t2p_l329_66e44cccec_0 = local_t2p_l329_66e44cccec_0._value if not local_t2p_l329_66e44cccec_0._state else local_t2p_l329_66e44cccec_0.get()
        local_t2p_l330_a7a556d2e6_1 = local_t2p_l330_a7a556d2e6_1._value if not local_t2p_l330_a7a556d2e6_1._state else local_t2p_l330_a7a556d2e6_1.get()
        local_t2p_l332_2e8e5cea2c_3 = local_t2p_l332_2e8e5cea2c_3._value if not local_t2p_l332_2e8e5cea2c_3._state else local_t2p_l332_2e8e5cea2c_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_5c029d59aa, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_5c029d59aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_5c029d59aa = True
    try:
        value_5 = local_t2p_l332_2e8e5cea2c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l329_66e44cccec_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l330_a7a556d2e6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l332_2e8e5cea2c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_packages_client_web_src_window_drag_reca_64b3153062(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_4a2f769c4d = False
def fn_packages_client_web_src_window_drag_reca_4a2f769c4d(state, local_t2p_l333_c4a0bbdee7_0, local_t2p_l334_b526001ead_1, local_t2p_l335_a902c26e78_2, local_t2p_l336_38fbb941ca_3, local_t2p_l337_e2a8cb9c5b_4, local_t2p_l338_73e917c1d2_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_4a2f769c4d"
    if not _by_value:
        local_t2p_l333_c4a0bbdee7_0 = local_t2p_l333_c4a0bbdee7_0._value if not local_t2p_l333_c4a0bbdee7_0._state else local_t2p_l333_c4a0bbdee7_0.get()
        local_t2p_l334_b526001ead_1 = local_t2p_l334_b526001ead_1._value if not local_t2p_l334_b526001ead_1._state else local_t2p_l334_b526001ead_1.get()
        local_t2p_l338_73e917c1d2_5 = local_t2p_l338_73e917c1d2_5._value if not local_t2p_l338_73e917c1d2_5._state else local_t2p_l338_73e917c1d2_5.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_4a2f769c4d, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_4a2f769c4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_4a2f769c4d = True
    try:
        value_7 = local_t2p_l334_b526001ead_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l338_73e917c1d2_5
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "target", True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l339_697156627f_13 = _Cell(value_13)
        value_15 = local_t2p_l339_697156627f_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_16, "movesRows", True, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = local_t2p_l333_c4a0bbdee7_0
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = _Vector([], 0)
            local_t2p_l340_8671252379_22 = _Cell(value_22)
            value_24 = local_t2p_l340_8671252379_22
            value_25 = value_24
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_25, "arm", True, True)
        else:
            pass
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_486f7b0972 = False
def fn_packages_client_web_src_window_drag_reca_486f7b0972(state, local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1, local_t2p_l343_a5205c3b57_2, local_t2p_l344_14dfc5db96_3, local_t2p_l345_3f7dd99a61_4, local_t2p_l346_6915abd1f2_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_486f7b0972"
    if not _by_value:
        local_t2p_l341_e05c5baa67_0 = local_t2p_l341_e05c5baa67_0._value if not local_t2p_l341_e05c5baa67_0._state else local_t2p_l341_e05c5baa67_0.get()
        local_t2p_l342_b343c6b969_1 = local_t2p_l342_b343c6b969_1._value if not local_t2p_l342_b343c6b969_1._state else local_t2p_l342_b343c6b969_1.get()
        local_t2p_l343_a5205c3b57_2 = local_t2p_l343_a5205c3b57_2._value if not local_t2p_l343_a5205c3b57_2._state else local_t2p_l343_a5205c3b57_2.get()
        local_t2p_l344_14dfc5db96_3 = local_t2p_l344_14dfc5db96_3._value if not local_t2p_l344_14dfc5db96_3._state else local_t2p_l344_14dfc5db96_3.get()
        local_t2p_l346_6915abd1f2_5 = local_t2p_l346_6915abd1f2_5._value if not local_t2p_l346_6915abd1f2_5._state else local_t2p_l346_6915abd1f2_5.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_486f7b0972, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_486f7b0972:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_486f7b0972 = True
    try:
        value_7 = local_t2p_l341_e05c5baa67_0
        value_8 = local_t2p_l342_b343c6b969_1
        value_9 = local_t2p_l346_6915abd1f2_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l343_a5205c3b57_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l344_14dfc5db96_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l346_6915abd1f2_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_packages_client_web_src_window_drag_reca_4a2f769c4d(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_3095447a31 = False
def fn_packages_client_web_src_window_drag_reca_3095447a31(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2, local_t2p_l350_8dda48208b_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_3095447a31"
    if not _by_value:
        local_t2p_l347_8684e3be51_0 = local_t2p_l347_8684e3be51_0._value if not local_t2p_l347_8684e3be51_0._state else local_t2p_l347_8684e3be51_0.get()
        local_t2p_l348_5ae7dcd2e8_1 = local_t2p_l348_5ae7dcd2e8_1._value if not local_t2p_l348_5ae7dcd2e8_1._state else local_t2p_l348_5ae7dcd2e8_1.get()
        local_t2p_l350_8dda48208b_3 = local_t2p_l350_8dda48208b_3._value if not local_t2p_l350_8dda48208b_3._state else local_t2p_l350_8dda48208b_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_3095447a31, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_3095447a31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_3095447a31 = True
    try:
        value_5 = local_t2p_l348_5ae7dcd2e8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l350_8dda48208b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l347_8684e3be51_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l350_8dda48208b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l350_8dda48208b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_packages_client_web_src_window_drag_reca_4bf1ff09e1(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_c5a47e5039 = False
def fn_packages_client_web_src_window_drag_reca_c5a47e5039(state, local_t2p_l351_b2d5fd1391_0, local_t2p_l352_a99d0414e6_1, local_t2p_l353_e7ab0aad91_2, local_t2p_l354_3cc7795cc5_3, local_t2p_l355_f589554cb5_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_c5a47e5039"
    if not _by_value:
        local_t2p_l351_b2d5fd1391_0 = local_t2p_l351_b2d5fd1391_0._value if not local_t2p_l351_b2d5fd1391_0._state else local_t2p_l351_b2d5fd1391_0.get()
        local_t2p_l355_f589554cb5_4 = local_t2p_l355_f589554cb5_4._value if not local_t2p_l355_f589554cb5_4._state else local_t2p_l355_f589554cb5_4.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_c5a47e5039, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_c5a47e5039:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_c5a47e5039 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_window_drag_reca_3095447a31(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(fn_packages_client_web_src_window_drag_reca_3095447a31, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_3095447a31), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_window_drag_recall_ts:7023", "touchesRows", 2.0, "", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l355_f589554cb5_4
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l351_b2d5fd1391_0
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        local_t2p_l356_bd67c8ae33_13 = value_13
        value_15 = local_t2p_l356_bd67c8ae33_13
        value_16 = "keys"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l357_942e417ea2_18 = value_18
        value_20 = local_t2p_l356_bd67c8ae33_13
        value_21 = local_t2p_l357_942e417ea2_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l358_0a0b7adb78_22 = value_22
        value_24 = local_t2p_l358_0a0b7adb78_22
        value_25 = local_t2p_l356_bd67c8ae33_13
        value_26 = local_t2p_l357_942e417ea2_18
        value_27 = _Vector([], 0)
        local_t2p_l359_4d42653e51_27 = _Cell(value_27)
        value_29 = local_t2p_l359_4d42653e51_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_30, True)
        value_32 = value_31
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_11, value_33], 2)
        local_t2p_l360_0fb3d2e78f_34 = _Cell(value_34)
        value_36 = local_t2p_l360_0fb3d2e78f_34
        value_37 = value_36
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_37, "touchesRows", True, True)
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_49d87a3ea3 = False
def fn_packages_client_web_src_window_drag_reca_49d87a3ea3(state, local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3, local_t2p_l365_dc11485d25_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_49d87a3ea3"
    if not _by_value:
        local_t2p_l361_5f6d7b4964_0 = local_t2p_l361_5f6d7b4964_0._value if not local_t2p_l361_5f6d7b4964_0._state else local_t2p_l361_5f6d7b4964_0.get()
        local_t2p_l362_879b73cb89_1 = local_t2p_l362_879b73cb89_1._value if not local_t2p_l362_879b73cb89_1._state else local_t2p_l362_879b73cb89_1.get()
        local_t2p_l363_609a962c3d_2 = local_t2p_l363_609a962c3d_2._value if not local_t2p_l363_609a962c3d_2._state else local_t2p_l363_609a962c3d_2.get()
        local_t2p_l365_dc11485d25_4 = local_t2p_l365_dc11485d25_4._value if not local_t2p_l365_dc11485d25_4._state else local_t2p_l365_dc11485d25_4.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_49d87a3ea3, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_49d87a3ea3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_49d87a3ea3 = True
    try:
        value_6 = local_t2p_l361_5f6d7b4964_0
        value_7 = local_t2p_l365_dc11485d25_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l362_879b73cb89_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l363_609a962c3d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l365_dc11485d25_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_packages_client_web_src_window_drag_reca_c5a47e5039(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_78936de6b7 = False
def fn_packages_client_web_src_window_drag_reca_78936de6b7(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3, local_t2p_l370_2b87c65c33_4, local_t2p_l371_6ecd3c440e_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_78936de6b7"
    if not _by_value:
        local_t2p_l366_a68c10f84e_0 = local_t2p_l366_a68c10f84e_0._value if not local_t2p_l366_a68c10f84e_0._state else local_t2p_l366_a68c10f84e_0.get()
        local_t2p_l367_14d9630820_1 = local_t2p_l367_14d9630820_1._value if not local_t2p_l367_14d9630820_1._state else local_t2p_l367_14d9630820_1.get()
        local_t2p_l371_6ecd3c440e_5 = local_t2p_l371_6ecd3c440e_5._value if not local_t2p_l371_6ecd3c440e_5._state else local_t2p_l371_6ecd3c440e_5.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_78936de6b7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_78936de6b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_78936de6b7 = True
    try:
        value_7 = local_t2p_l371_6ecd3c440e_5
        local_t2p_l372_e9c71ca793_7 = value_7
        value_9 = local_t2p_l372_e9c71ca793_7
        value_10 = "some"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l373_fd1ef3ff75_12 = value_12
        value_14 = local_t2p_l372_e9c71ca793_7
        value_15 = local_t2p_l373_fd1ef3ff75_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l374_9ec5c4477e_16 = value_16
        value_18 = local_t2p_l374_9ec5c4477e_16
        value_19 = local_t2p_l372_e9c71ca793_7
        value_20 = local_t2p_l373_fd1ef3ff75_12
        value_21 = local_t2p_l366_a68c10f84e_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_packages_client_web_src_window_drag_reca_49d87a3ea3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(fn_packages_client_web_src_window_drag_reca_49d87a3ea3, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_49d87a3ea3), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l375_d66d67585e_29 = _Cell(value_29)
        value_31 = local_t2p_l375_d66d67585e_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_32, True)
        value_34 = value_33
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_36 = local_t2p_l367_14d9630820_1
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_39 = _Vector([], 0)
            local_t2p_l376_fb16f85676_39 = _Cell(value_39)
            value_41 = local_t2p_l376_fb16f85676_39
            value_42 = value_41
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_37, value_38, value_42, "arm", True, True)
        else:
            pass
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_e31dc8e0d5 = False
def fn_packages_client_web_src_window_drag_reca_e31dc8e0d5(state, local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, local_t2p_l380_2a14d53fa9_3, local_t2p_l381_1f63369ed3_4, local_t2p_l382_eec980ca0d_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_e31dc8e0d5"
    if not _by_value:
        local_t2p_l377_3c3776ac74_0 = local_t2p_l377_3c3776ac74_0._value if not local_t2p_l377_3c3776ac74_0._state else local_t2p_l377_3c3776ac74_0.get()
        local_t2p_l378_4cbf8bf8ea_1 = local_t2p_l378_4cbf8bf8ea_1._value if not local_t2p_l378_4cbf8bf8ea_1._state else local_t2p_l378_4cbf8bf8ea_1.get()
        local_t2p_l379_bc5cb47596_2 = local_t2p_l379_bc5cb47596_2._value if not local_t2p_l379_bc5cb47596_2._state else local_t2p_l379_bc5cb47596_2.get()
        local_t2p_l380_2a14d53fa9_3 = local_t2p_l380_2a14d53fa9_3._value if not local_t2p_l380_2a14d53fa9_3._state else local_t2p_l380_2a14d53fa9_3.get()
        local_t2p_l382_eec980ca0d_5 = local_t2p_l382_eec980ca0d_5._value if not local_t2p_l382_eec980ca0d_5._state else local_t2p_l382_eec980ca0d_5.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_e31dc8e0d5, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_e31dc8e0d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_e31dc8e0d5 = True
    try:
        value_7 = local_t2p_l377_3c3776ac74_0
        value_8 = local_t2p_l378_4cbf8bf8ea_1
        value_9 = local_t2p_l382_eec980ca0d_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l379_bc5cb47596_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l380_2a14d53fa9_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l382_eec980ca0d_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_packages_client_web_src_window_drag_reca_78936de6b7(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_2a4364f73d = False
def fn_packages_client_web_src_window_drag_reca_2a4364f73d(state, local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l390_a7b6cdc305_7, local_t2p_l391_0a6d4143c5_8, local_t2p_l392_0156687b58_9, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_2a4364f73d"
    if not _by_value:
        local_t2p_l383_c3ad26a57c_0 = local_t2p_l383_c3ad26a57c_0._value if not local_t2p_l383_c3ad26a57c_0._state else local_t2p_l383_c3ad26a57c_0.get()
        local_t2p_l384_0b8bfe78f7_1 = local_t2p_l384_0b8bfe78f7_1._value if not local_t2p_l384_0b8bfe78f7_1._state else local_t2p_l384_0b8bfe78f7_1.get()
        local_t2p_l385_56d5c46ce1_2 = local_t2p_l385_56d5c46ce1_2._value if not local_t2p_l385_56d5c46ce1_2._state else local_t2p_l385_56d5c46ce1_2.get()
        local_t2p_l386_24bcf44e94_3 = local_t2p_l386_24bcf44e94_3._value if not local_t2p_l386_24bcf44e94_3._state else local_t2p_l386_24bcf44e94_3.get()
        local_t2p_l387_4172b1a838_4 = local_t2p_l387_4172b1a838_4._value if not local_t2p_l387_4172b1a838_4._state else local_t2p_l387_4172b1a838_4.get()
        local_t2p_l388_6f31287587_5 = local_t2p_l388_6f31287587_5._value if not local_t2p_l388_6f31287587_5._state else local_t2p_l388_6f31287587_5.get()
        local_t2p_l389_3da7494dc8_6 = local_t2p_l389_3da7494dc8_6._value if not local_t2p_l389_3da7494dc8_6._state else local_t2p_l389_3da7494dc8_6.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_2a4364f73d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f09182f196e, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_2a4364f73d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_2a4364f73d = True
    try:
        value_11 = True
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        local_t2p_l393_684f42a4bb_12 = value_12
        value_14 = local_t2p_l386_24bcf44e94_3
        value_15 = local_t2p_l393_684f42a4bb_12
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_15, True)
        value_17 = local_t2p_l393_684f42a4bb_12
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l389_3da7494dc8_6
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        local_t2p_l394_ee865972b1_21 = value_21
        value_23 = local_t2p_l394_ee865972b1_21
        value_24 = "disconnect"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l395_a63f6b0a08_26 = value_26
        value_28 = local_t2p_l394_ee865972b1_21
        value_29 = local_t2p_l395_a63f6b0a08_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l396_9ca710b6bd_30 = value_30
        value_32 = local_t2p_l396_9ca710b6bd_30
        value_33 = local_t2p_l394_ee865972b1_21
        value_34 = local_t2p_l395_a63f6b0a08_26
        value_35 = _Vector([], 0)
        local_t2p_l397_42544d1d8d_35 = _Cell(value_35)
        value_37 = local_t2p_l397_42544d1d8d_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_38, True)
        value_40 = value_39
        value_41 = state.global_packages_client_web_src_window_drag_reca_49b7c10b36
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_41, "MOTION_EVENTS", True)
        value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_42, True)
        local_t2p_l398_6356d2a8f4_43 = value_43
        value_45 = local_t2p_l398_6356d2a8f4_43
        value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_45, 0.0, True)
        local_t2p_l399_3667e9a70a_46 = value_46
        value_48 = None
        try:
            try:
                while True:
                    value_50 = local_t2p_l399_3667e9a70a_46
                    value_51 = value_50 >= 0.0
                    value_52 = value_51
                    if not value_52:
                        break
                    try:
                        def value_53():
                            nonlocal local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l399_3667e9a70a_46
                            value_54 = local_t2p_l398_6356d2a8f4_43
                            value_55 = local_t2p_l399_3667e9a70a_46
                            value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_54, value_55, True)
                            value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_56, True)
                            local_t2p_l400_502dc902b0_57 = value_57
                            value_59 = local_t2p_l383_c3ad26a57c_0
                            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
                            local_t2p_l401_708029a851_60 = value_60
                            value_62 = local_t2p_l401_708029a851_60
                            value_63 = "removeEventListener"
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
                            local_t2p_l402_f15f260e94_65 = value_65
                            value_67 = local_t2p_l401_708029a851_60
                            value_68 = local_t2p_l402_f15f260e94_65
                            value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
                            local_t2p_l403_6b35d8057f_69 = value_69
                            value_71 = local_t2p_l403_6b35d8057f_69
                            value_72 = local_t2p_l401_708029a851_60
                            value_73 = local_t2p_l402_f15f260e94_65
                            value_74 = local_t2p_l400_502dc902b0_57
                            value_75 = value_74
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                            value_77 = _Cell(value_76)
                            value_78 = local_t2p_l388_6f31287587_5
                            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
                            value_80 = _Cell(value_79)
                            value_81 = True
                            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                            value_83 = _Cell(value_82)
                            value_84 = _Vector([value_77, value_80, value_83], 3)
                            local_t2p_l404_5f22ac6c13_84 = _Cell(value_84)
                            value_86 = local_t2p_l404_5f22ac6c13_84
                            value_87 = value_86
                            value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_87, True)
                            value_89 = value_88
                        value_53()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_90():
                            nonlocal local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l399_3667e9a70a_46
                            value_91 = local_t2p_l398_6356d2a8f4_43
                            value_92 = local_t2p_l399_3667e9a70a_46
                            value_93 = value_92 + 1.0
                            value_94 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_91, value_93, True)
                            local_t2p_l399_3667e9a70a_46 = value_94
                        value_90()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_49:
                if value_49.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l405_1e5446f27f_94 = _Cell(value_49.value)
                    value_96 = None
                    try:
                        try:
                            def value_98():
                                nonlocal local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l399_3667e9a70a_46
                                value_99 = local_t2p_l398_6356d2a8f4_43
                                value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_99, True)
                            value_98()
                        except _Thrown as value_97:
                            if value_97.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l406_d8306e591d_100 = _Cell(value_97.value)
                            else:
                                raise
                    except BaseException as value_97:
                        value_96 = value_97
                    if not isinstance(value_96, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_96):
                                pass
                        except BaseException as value_97:
                            value_96 = value_97
                    if value_96 is not None:
                        raise value_96
                    value_102 = local_t2p_l405_1e5446f27f_94._value if not local_t2p_l405_1e5446f27f_94._state else local_t2p_l405_1e5446f27f_94.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_102, True)
                else:
                    raise
        except BaseException as value_49:
            value_48 = value_49
        if not isinstance(value_48, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_48):
                    value_103 = local_t2p_l398_6356d2a8f4_43
                    value_104 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_103, True)
            except BaseException as value_49:
                value_48 = value_49
        if value_48 is not None:
            raise value_48
        value_105 = local_t2p_l387_4172b1a838_4
        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
        value_107 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_106, value_107, True)
        value_109 = not (value_108)
        value_110 = value_109
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_111, True)
        if value_112:
            value_113 = local_t2p_l387_4172b1a838_4
            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_116 = _Vector([], 0)
            local_t2p_l407_abe4c55afc_116 = _Cell(value_116)
            value_118 = local_t2p_l407_abe4c55afc_116
            value_119 = value_118
            value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_114, value_115, value_119, "cancelPending", True, True)
        else:
            pass
        value_121 = local_t2p_l385_56d5c46ce1_2
        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
        local_t2p_l408_0278637f05_122 = value_122
        value_124 = local_t2p_l408_0278637f05_122
        value_125 = "values"
        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
        value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_124, value_126, True)
        local_t2p_l409_9f61996219_127 = value_127
        value_129 = local_t2p_l408_0278637f05_122
        value_130 = local_t2p_l409_9f61996219_127
        value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_129, value_130, True)
        local_t2p_l410_988862de5b_131 = value_131
        value_133 = local_t2p_l410_988862de5b_131
        value_134 = local_t2p_l408_0278637f05_122
        value_135 = local_t2p_l409_9f61996219_127
        value_136 = _Vector([], 0)
        local_t2p_l411_d1da75cbbd_136 = _Cell(value_136)
        value_138 = local_t2p_l411_d1da75cbbd_136
        value_139 = value_138
        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_133, value_134, value_135, value_139, True)
        value_141 = value_140
        value_142 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_141, True)
        local_t2p_l412_d6f2a82f83_142 = value_142
        value_144 = local_t2p_l412_d6f2a82f83_142
        value_145 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_144, 0.0, True)
        local_t2p_l413_db0194291d_145 = value_145
        value_147 = None
        try:
            try:
                while True:
                    value_149 = local_t2p_l413_db0194291d_145
                    value_150 = value_149 >= 0.0
                    value_151 = value_150
                    if not value_151:
                        break
                    try:
                        def value_152():
                            nonlocal local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l413_db0194291d_145
                            value_153 = local_t2p_l412_d6f2a82f83_142
                            value_154 = local_t2p_l413_db0194291d_145
                            value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_153, value_154, True)
                            local_t2p_l414_2e85eb511f_155 = value_155
                            value_157 = local_t2p_l414_2e85eb511f_155
                            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_159 = _Vector([], 0)
                            local_t2p_l415_301f0c8f2d_159 = _Cell(value_159)
                            value_161 = local_t2p_l415_301f0c8f2d_159
                            value_162 = value_161
                            value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_157, value_158, value_162, "dispose", True, True)
                        value_152()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_164():
                            nonlocal local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l413_db0194291d_145
                            value_165 = local_t2p_l412_d6f2a82f83_142
                            value_166 = local_t2p_l413_db0194291d_145
                            value_167 = value_166 + 1.0
                            value_168 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_165, value_167, True)
                            local_t2p_l413_db0194291d_145 = value_168
                        value_164()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_148:
                if value_148.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l416_80449e707c_168 = _Cell(value_148.value)
                    value_170 = None
                    try:
                        try:
                            def value_172():
                                nonlocal local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, local_t2p_l385_56d5c46ce1_2, local_t2p_l386_24bcf44e94_3, local_t2p_l387_4172b1a838_4, local_t2p_l388_6f31287587_5, local_t2p_l389_3da7494dc8_6, local_t2p_l413_db0194291d_145
                                value_173 = local_t2p_l412_d6f2a82f83_142
                                value_174 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_173, True)
                            value_172()
                        except _Thrown as value_171:
                            if value_171.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l417_d86c330bbb_174 = _Cell(value_171.value)
                            else:
                                raise
                    except BaseException as value_171:
                        value_170 = value_171
                    if not isinstance(value_170, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_170):
                                pass
                        except BaseException as value_171:
                            value_170 = value_171
                    if value_170 is not None:
                        raise value_170
                    value_176 = local_t2p_l416_80449e707c_168._value if not local_t2p_l416_80449e707c_168._state else local_t2p_l416_80449e707c_168.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_176, True)
                else:
                    raise
        except BaseException as value_148:
            value_147 = value_148
        if not isinstance(value_147, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_147):
                    value_177 = local_t2p_l412_d6f2a82f83_142
                    value_178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_177, True)
            except BaseException as value_148:
                value_147 = value_148
        if value_147 is not None:
            raise value_147
        value_179 = local_t2p_l385_56d5c46ce1_2
        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
        local_t2p_l418_86f5d81ddc_180 = value_180
        value_182 = local_t2p_l418_86f5d81ddc_180
        value_183 = "clear"
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
        value_185 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_182, value_184, True)
        local_t2p_l419_2e543eb58d_185 = value_185
        value_187 = local_t2p_l418_86f5d81ddc_180
        value_188 = local_t2p_l419_2e543eb58d_185
        value_189 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_187, value_188, True)
        local_t2p_l420_2323411c5e_189 = value_189
        value_191 = local_t2p_l420_2323411c5e_189
        value_192 = local_t2p_l418_86f5d81ddc_180
        value_193 = local_t2p_l419_2e543eb58d_185
        value_194 = _Vector([], 0)
        local_t2p_l421_8683cd7679_194 = _Cell(value_194)
        value_196 = local_t2p_l421_8683cd7679_194
        value_197 = value_196
        value_198 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_191, value_192, value_193, value_197, True)
        value_199 = value_198
        value_200 = local_t2p_l384_0b8bfe78f7_1
        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
        local_t2p_l422_e0d8907585_201 = value_201
        value_203 = local_t2p_l422_e0d8907585_201
        value_204 = "clear"
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
        value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_203, value_205, True)
        local_t2p_l423_fc274b76e1_206 = value_206
        value_208 = local_t2p_l422_e0d8907585_201
        value_209 = local_t2p_l423_fc274b76e1_206
        value_210 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_208, value_209, True)
        local_t2p_l424_7b20a309d4_210 = value_210
        value_212 = local_t2p_l424_7b20a309d4_210
        value_213 = local_t2p_l422_e0d8907585_201
        value_214 = local_t2p_l423_fc274b76e1_206
        value_215 = _Vector([], 0)
        local_t2p_l425_ecf64a3b95_215 = _Cell(value_215)
        value_217 = local_t2p_l425_ecf64a3b95_215
        value_218 = value_217
        value_219 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_212, value_213, value_214, value_218, True)
        value_220 = value_219
        value_221 = local_t2p_l383_c3ad26a57c_0
        value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221, True)
        value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_222, "body", True)
        local_t2p_l426_7af04a8f4d_223 = value_223
        value_225 = local_t2p_l426_7af04a8f4d_223
        value_226 = "removeAttribute"
        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
        value_228 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_225, value_227, True)
        local_t2p_l427_7597dba74e_228 = value_228
        value_230 = local_t2p_l426_7af04a8f4d_223
        value_231 = local_t2p_l427_7597dba74e_228
        value_232 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_230, value_231, True)
        local_t2p_l428_bb839307d8_232 = value_232
        value_234 = local_t2p_l428_bb839307d8_232
        value_235 = local_t2p_l426_7af04a8f4d_223
        value_236 = local_t2p_l427_7597dba74e_228
        value_237 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_237 = value_237._value if not value_237._state else value_237.get()
        value_238 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_237, "RECALL_MARK", "RECALL_MARK", True)
        value_239 = _Cell(value_238)
        value_240 = _Vector([value_239], 1)
        local_t2p_l429_566fb868c4_240 = _Cell(value_240)
        value_242 = local_t2p_l429_566fb868c4_240
        value_243 = value_242
        value_244 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_234, value_235, value_236, value_243, True)
        value_245 = value_244
        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_246)
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_reca_d1c348cc68(state, local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1, local_t2p_l432_a407c87dff_2, local_t2p_l433_9754cc4ce1_3, local_t2p_l434_82ee72bd7a_4, local_t2p_l435_db9aa165d2_5, local_t2p_l436_f9299e6a57_6, local_t2p_l437_889804e607_7, local_t2p_l438_aa2616c465_8, local_t2p_l439_3c123da189_9, local_t2p_l440_8d797c0d3a_10, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_d1c348cc68"
    if not _by_value:
        local_t2p_l430_688a88d892_0 = local_t2p_l430_688a88d892_0._value if not local_t2p_l430_688a88d892_0._state else local_t2p_l430_688a88d892_0.get()
        local_t2p_l431_a3c7a6ae7b_1 = local_t2p_l431_a3c7a6ae7b_1._value if not local_t2p_l431_a3c7a6ae7b_1._state else local_t2p_l431_a3c7a6ae7b_1.get()
        local_t2p_l432_a407c87dff_2 = local_t2p_l432_a407c87dff_2._value if not local_t2p_l432_a407c87dff_2._state else local_t2p_l432_a407c87dff_2.get()
        local_t2p_l433_9754cc4ce1_3 = local_t2p_l433_9754cc4ce1_3._value if not local_t2p_l433_9754cc4ce1_3._state else local_t2p_l433_9754cc4ce1_3.get()
        local_t2p_l434_82ee72bd7a_4 = local_t2p_l434_82ee72bd7a_4._value if not local_t2p_l434_82ee72bd7a_4._state else local_t2p_l434_82ee72bd7a_4.get()
        local_t2p_l435_db9aa165d2_5 = local_t2p_l435_db9aa165d2_5._value if not local_t2p_l435_db9aa165d2_5._state else local_t2p_l435_db9aa165d2_5.get()
        local_t2p_l436_f9299e6a57_6 = local_t2p_l436_f9299e6a57_6._value if not local_t2p_l436_f9299e6a57_6._state else local_t2p_l436_f9299e6a57_6.get()
        local_t2p_l437_889804e607_7 = local_t2p_l437_889804e607_7._value if not local_t2p_l437_889804e607_7._state else local_t2p_l437_889804e607_7.get()
        local_t2p_l438_aa2616c465_8 = local_t2p_l438_aa2616c465_8._value if not local_t2p_l438_aa2616c465_8._state else local_t2p_l438_aa2616c465_8.get()
        local_t2p_l440_8d797c0d3a_10 = local_t2p_l440_8d797c0d3a_10._value if not local_t2p_l440_8d797c0d3a_10._state else local_t2p_l440_8d797c0d3a_10.get()
    try:
        value_12 = local_t2p_l430_688a88d892_0
        value_13 = local_t2p_l431_a3c7a6ae7b_1
        value_14 = local_t2p_l432_a407c87dff_2
        value_15 = local_t2p_l433_9754cc4ce1_3
        value_16 = local_t2p_l434_82ee72bd7a_4
        value_17 = local_t2p_l435_db9aa165d2_5
        value_18 = local_t2p_l436_f9299e6a57_6
        value_19 = local_t2p_l440_8d797c0d3a_10
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l437_889804e607_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l438_aa2616c465_8
        value_24 = _Cell(value_23)
        value_25 = fn_packages_client_web_src_window_drag_reca_2a4364f73d(state, value_12, value_13, value_14, value_15, value_16, value_17, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_414d4c91f4 = False
def fn_packages_client_web_src_window_drag_reca_414d4c91f4(state, local_t2p_l441_8510a59661_0, local_t2p_l442_981916214f_1, local_t2p_l443_7cdff1acde_2, local_t2p_l444_0c7325cf67_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_414d4c91f4"
    if not _by_value:
        local_t2p_l441_8510a59661_0 = local_t2p_l441_8510a59661_0._value if not local_t2p_l441_8510a59661_0._state else local_t2p_l441_8510a59661_0.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_414d4c91f4, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_414d4c91f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_414d4c91f4 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "cancelAnimationFrame", True, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l441_8510a59661_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l445_8af2c7bced_10 = _Cell(value_10)
        value_12 = local_t2p_l445_8af2c7bced_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_13, "cancelAnimationFrame", True, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_reca_549d561f45(state, local_t2p_l446_a340583acc_0, local_t2p_l447_55e12650b7_1, local_t2p_l448_5962b1b3fa_2, local_t2p_l449_a4336b834a_3, local_t2p_l450_ac16e4845a_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_549d561f45"
    if not _by_value:
        local_t2p_l446_a340583acc_0 = local_t2p_l446_a340583acc_0._value if not local_t2p_l446_a340583acc_0._state else local_t2p_l446_a340583acc_0.get()
        local_t2p_l447_55e12650b7_1 = local_t2p_l447_55e12650b7_1._value if not local_t2p_l447_55e12650b7_1._state else local_t2p_l447_55e12650b7_1.get()
        local_t2p_l448_5962b1b3fa_2 = local_t2p_l448_5962b1b3fa_2._value if not local_t2p_l448_5962b1b3fa_2._state else local_t2p_l448_5962b1b3fa_2.get()
        local_t2p_l450_ac16e4845a_4 = local_t2p_l450_ac16e4845a_4._value if not local_t2p_l450_ac16e4845a_4._state else local_t2p_l450_ac16e4845a_4.get()
    try:
        value_6 = local_t2p_l446_a340583acc_0
        value_7 = local_t2p_l450_ac16e4845a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l447_55e12650b7_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l448_5962b1b3fa_2
        value_12 = _Cell(value_11)
        value_13 = fn_packages_client_web_src_window_drag_reca_414d4c91f4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_4a8c691626 = False
def fn_packages_client_web_src_window_drag_reca_4a8c691626(state, local_t2p_l451_be64301109_0, local_t2p_l452_bb5b1c697e_1, local_t2p_l453_89415d9cf4_2):
    "Generated function: fn_packages_client_web_src_window_drag_reca_4a8c691626"
    global _linked_fn_packages_client_web_src_window_drag_reca_4a8c691626, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_4a8c691626:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_4a8c691626 = True
    _leaf_result = None
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_4
    return _leaf_result

def fn_packages_client_web_src_window_drag_reca_ffe4d8d972(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_ffe4d8d972"
    if not _by_value:
        local_t2p_l454_5c168e2a85_0 = local_t2p_l454_5c168e2a85_0._value if not local_t2p_l454_5c168e2a85_0._state else local_t2p_l454_5c168e2a85_0.get()
        local_t2p_l455_0676711305_1 = local_t2p_l455_0676711305_1._value if not local_t2p_l455_0676711305_1._state else local_t2p_l455_0676711305_1.get()
        local_t2p_l457_5c93c63624_3 = local_t2p_l457_5c93c63624_3._value if not local_t2p_l457_5c93c63624_3._state else local_t2p_l457_5c93c63624_3.get()
    try:
        value_5 = local_t2p_l457_5c93c63624_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l454_5c168e2a85_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l455_0676711305_1
        value_10 = _Cell(value_9)
        value_11 = fn_packages_client_web_src_window_drag_reca_4a8c691626(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_55709e2840 = False
def fn_packages_client_web_src_window_drag_reca_55709e2840(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_55709e2840"
    if not _by_value:
        local_t2p_l458_738c2d6f83_0 = local_t2p_l458_738c2d6f83_0._value if not local_t2p_l458_738c2d6f83_0._state else local_t2p_l458_738c2d6f83_0.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_55709e2840, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_55709e2840:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_55709e2840 = True
    try:
        value_5 = local_t2p_l458_738c2d6f83_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        local_t2p_l462_8dbc4a143e_6 = value_6
        value_8 = local_t2p_l462_8dbc4a143e_6
        value_9 = "disconnect"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l463_04970c883d_11 = value_11
        value_13 = local_t2p_l462_8dbc4a143e_6
        value_14 = local_t2p_l463_04970c883d_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l464_06b95a23fa_15 = value_15
        value_17 = local_t2p_l464_06b95a23fa_15
        value_18 = local_t2p_l462_8dbc4a143e_6
        value_19 = local_t2p_l463_04970c883d_11
        value_20 = _Vector([], 0)
        local_t2p_l465_674f3ec0aa_20 = _Cell(value_20)
        value_22 = local_t2p_l465_674f3ec0aa_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_reca_8ad6dbf7f8(state, local_t2p_l466_b2a921a891_0, local_t2p_l467_77efe3b9a4_1, local_t2p_l468_2160f67ed6_2, local_t2p_l469_aa49a37ac2_3, local_t2p_l470_0dc2b312c2_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_8ad6dbf7f8"
    if not _by_value:
        local_t2p_l466_b2a921a891_0 = local_t2p_l466_b2a921a891_0._value if not local_t2p_l466_b2a921a891_0._state else local_t2p_l466_b2a921a891_0.get()
        local_t2p_l467_77efe3b9a4_1 = local_t2p_l467_77efe3b9a4_1._value if not local_t2p_l467_77efe3b9a4_1._state else local_t2p_l467_77efe3b9a4_1.get()
        local_t2p_l468_2160f67ed6_2 = local_t2p_l468_2160f67ed6_2._value if not local_t2p_l468_2160f67ed6_2._state else local_t2p_l468_2160f67ed6_2.get()
        local_t2p_l470_0dc2b312c2_4 = local_t2p_l470_0dc2b312c2_4._value if not local_t2p_l470_0dc2b312c2_4._state else local_t2p_l470_0dc2b312c2_4.get()
    try:
        value_6 = local_t2p_l466_b2a921a891_0
        value_7 = local_t2p_l470_0dc2b312c2_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l467_77efe3b9a4_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l468_2160f67ed6_2
        value_12 = _Cell(value_11)
        value_13 = fn_packages_client_web_src_window_drag_reca_55709e2840(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_bd308e316c = False
def fn_packages_client_web_src_window_drag_reca_bd308e316c(state, local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, local_t2p_l473_c953517ffb_2, local_t2p_l474_1c07885d0b_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_reca_bd308e316c"
    if not _by_value:
        local_t2p_l471_c83676c4ec_0 = local_t2p_l471_c83676c4ec_0._value if not local_t2p_l471_c83676c4ec_0._state else local_t2p_l471_c83676c4ec_0.get()
        local_t2p_l472_0e053d156a_1 = local_t2p_l472_0e053d156a_1._value if not local_t2p_l472_0e053d156a_1._state else local_t2p_l472_0e053d156a_1.get()
        local_t2p_l474_1c07885d0b_3 = local_t2p_l474_1c07885d0b_3._value if not local_t2p_l474_1c07885d0b_3._state else local_t2p_l474_1c07885d0b_3.get()
    global _linked_fn_packages_client_web_src_window_drag_reca_bd308e316c, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_reca_bd308e316c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_reca_bd308e316c = True
    try:
        value_5 = local_t2p_l472_0e053d156a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l474_1c07885d0b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l471_c83676c4ec_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l474_1c07885d0b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_packages_client_web_src_window_drag_reca_bb98c6a23c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_reca_15d0e0a2fb(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_15d0e0a2fb"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_window_drag_reca_6d525cc8a2 = False
def fn_packages_client_web_src_window_drag_reca_6d525cc8a2(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_6d525cc8a2"
    global _linked_fn_packages_client_web_src_window_drag_reca_6d525cc8a2, unit_73e301235121
    if not _linked_fn_packages_client_web_src_window_drag_reca_6d525cc8a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_web_src_window_drag_reca_6d525cc8a2 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_window_drag_reca_bd308e316c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_packages_client_web_src_window_drag_reca_bd308e316c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_bd308e316c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_window_drag_recall_ts:2044", "installWindowDragRecall", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_9cc2f5ef72 = False
def fn_packages_client_web_src_window_drag_reca_9cc2f5ef72(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_reca_9cc2f5ef72"
    global _linked_fn_packages_client_web_src_window_drag_reca_9cc2f5ef72, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_9cc2f5ef72:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_9cc2f5ef72 = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_window_drag_reca_7299ff61d2(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_window_drag_reca_7299ff61d2, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_7299ff61d2), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_packages_client_web_src_window_drag_reca_dadd93e29c(state)
            def clone():
                return value_4()
            return _Function(fn_packages_client_web_src_window_drag_reca_dadd93e29c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_dadd93e29c), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_packages_client_web_src_window_drag_reca_92977b8591(state)
            def clone():
                return value_8()
            return _Function(fn_packages_client_web_src_window_drag_reca_92977b8591, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_92977b8591), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_packages_client_web_src_window_drag_reca_a0963dd5e9(state)
            def clone():
                return value_10()
            return _Function(fn_packages_client_web_src_window_drag_reca_a0963dd5e9, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_a0963dd5e9), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/window-drag/recall.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_ba80430658 = False
def fn_packages_client_web_src_window_drag_reca_ba80430658(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_ba80430658"
    global _linked_fn_packages_client_web_src_window_drag_reca_ba80430658, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_ba80430658:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_ba80430658 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ROW_SELECTOR", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_ac11bb4c9b = False
def fn_packages_client_web_src_window_drag_reca_ac11bb4c9b(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_ac11bb4c9b"
    global _linked_fn_packages_client_web_src_window_drag_reca_ac11bb4c9b, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_ac11bb4c9b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_ac11bb4c9b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "GRACE_FRAMES", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_29e7db1a82 = False
def fn_packages_client_web_src_window_drag_reca_29e7db1a82(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_29e7db1a82"
    global _linked_fn_packages_client_web_src_window_drag_reca_29e7db1a82, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_29e7db1a82:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_29e7db1a82 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "MOTION_EVENTS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_c722077cb4 = False
def fn_packages_client_web_src_window_drag_reca_c722077cb4(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_c722077cb4"
    global _linked_fn_packages_client_web_src_window_drag_reca_c722077cb4, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_c722077cb4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_c722077cb4 = True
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

def fn_packages_client_web_src_window_drag_reca_672a85a65b(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_reca_672a85a65b"
    try:
        value_1 = fn_packages_client_web_src_window_drag_reca_9cc2f5ef72(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
