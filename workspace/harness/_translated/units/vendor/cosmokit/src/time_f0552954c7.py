# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692 = False
def fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692"
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_time_ts_Time_76____824ce94807
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe(state, value_1, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "timezoneOffset", True, True)
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "numeric", False, True)
        local_t2p_l3_4724bf89c3_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "timeRegExp", False, True)
        local_t2p_l4_683efe3e44_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "setTimezoneOffset", True, True)
        local_t2p_l5_b0cb50bf84_10 = value_10
        value_12 = local_t2p_l5_b0cb50bf84_10
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getTimezoneOffset", True, True)
        local_t2p_l6_67104717c4_15 = value_15
        value_17 = local_t2p_l6_67104717c4_15
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_18, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getDateNumber", True, True)
        local_t2p_l7_cf2c831fd4_20 = value_20
        value_22 = local_t2p_l7_cf2c831fd4_20
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fromDateNumber", True, True)
        local_t2p_l8_73d7c64049_25 = value_25
        value_27 = local_t2p_l8_73d7c64049_25
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_28, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parseTime", True, True)
        local_t2p_l9_48b1474cb7_30 = value_30
        value_32 = local_t2p_l9_48b1474cb7_30
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_33, True)
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parseDate", True, True)
        local_t2p_l10_bfb1783f2d_35 = value_35
        value_37 = local_t2p_l10_bfb1783f2d_35
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_38, True)
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "format", True, True)
        local_t2p_l11_3de17e38ad_40 = value_40
        value_42 = local_t2p_l11_3de17e38ad_40
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_43, True)
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "toDigits", True, True)
        local_t2p_l12_ce5cecb714_45 = value_45
        value_47 = local_t2p_l12_ce5cecb714_45
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_48, True)
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "template", True, True)
        local_t2p_l13_7c5e0b83ce_50 = value_50
        value_52 = local_t2p_l13_7c5e0b83ce_50
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_53, True)
        value_55 = local_t2p_l5_b0cb50bf84_10
        value_56 = local_t2p_l2_2f5406a576_4
        value_57 = _Cell(value_56)
        def value_58(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _Cell(value_59)
                return value_58(value_60)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0), (state, capture0,))
        value_61 = value_58(value_57)
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "setTimezoneOffset", 1.0, "", True, True, value_61, True)
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_62, True)
        value_64 = local_t2p_l6_67104717c4_15
        value_65 = local_t2p_l2_2f5406a576_4
        value_66 = _Cell(value_65)
        def value_67(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_426_97da427d02(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                return value_67(value_69)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_426_97da427d02, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_426_97da427d02), (state, capture0,))
        value_70 = value_67(value_66)
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getTimezoneOffset", 0.0, "", True, True, value_70, True)
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_71, True)
        value_73 = local_t2p_l7_cf2c831fd4_20
        value_74 = local_t2p_l1_135d58562b_2
        value_75 = _Cell(value_74)
        value_76 = local_t2p_l2_2f5406a576_4
        value_77 = _Cell(value_76)
        def value_78(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_79 = capture0._value if not capture0._state else capture0.get()
                value_80 = _storage._copy_e18b50ad06c684(value_79, True)
                value_81 = _Cell(value_80)
                value_82 = capture1._value if not capture1._state else capture1.get()
                value_83 = _Cell(value_82)
                return value_78(value_81, value_83)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51), (state, capture0, capture1,))
        value_84 = value_78(value_75, value_77)
        value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getDateNumber", 0.0, "", True, True, value_84, True)
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_73, value_85, True)
        value_87 = local_t2p_l8_73d7c64049_25
        value_88 = local_t2p_l1_135d58562b_2
        value_89 = _Cell(value_88)
        value_90 = local_t2p_l2_2f5406a576_4
        value_91 = _Cell(value_90)
        def value_92(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_93 = capture0._value if not capture0._state else capture0.get()
                value_94 = _storage._copy_e18b50ad06c684(value_93, True)
                value_95 = _Cell(value_94)
                value_96 = capture1._value if not capture1._state else capture1.get()
                value_97 = _Cell(value_96)
                return value_92(value_95, value_97)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f), (state, capture0, capture1,))
        value_98 = value_92(value_89, value_91)
        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fromDateNumber", 2.0, "", True, True, value_98, True)
        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_87, value_99, True)
        value_101 = local_t2p_l9_48b1474cb7_30
        value_102 = local_t2p_l1_135d58562b_2
        value_103 = _Cell(value_102)
        value_104 = local_t2p_l4_683efe3e44_8
        value_105 = _Cell(value_104)
        def value_106(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_107 = capture0._value if not capture0._state else capture0.get()
                value_108 = _storage._copy_e18b50ad06c684(value_107, True)
                value_109 = _Cell(value_108)
                value_110 = capture1._value if not capture1._state else capture1.get()
                value_111 = _Cell(value_110)
                return value_106(value_109, value_111)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3), (state, capture0, capture1,))
        value_112 = value_106(value_103, value_105)
        value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "parseTime", 1.0, "", True, True, value_112, True)
        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_101, value_113, True)
        value_115 = local_t2p_l10_bfb1783f2d_35
        value_116 = local_t2p_l9_48b1474cb7_30
        value_117 = _Cell(value_116)
        def value_118(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_119 = capture0._value if not capture0._state else capture0.get()
                value_120 = _Cell(value_119)
                return value_118(value_120)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041), (state, capture0,))
        value_121 = value_118(value_117)
        value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "parseDate", 1.0, "", True, True, value_121, True)
        value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_115, value_122, True)
        value_124 = local_t2p_l11_3de17e38ad_40
        value_125 = local_t2p_l1_135d58562b_2
        value_126 = _Cell(value_125)
        def value_127(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_128 = capture0._value if not capture0._state else capture0.get()
                value_129 = _storage._copy_e18b50ad06c684(value_128, True)
                value_130 = _Cell(value_129)
                return value_127(value_130)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd), (state, capture0,))
        value_131 = value_127(value_126)
        value_132 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "format", 1.0, "", True, True, value_131, True)
        value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_124, value_132, True)
        value_134 = local_t2p_l12_ce5cecb714_45
        def value_135():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_135()
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c), (state, ))
        value_136 = value_135()
        value_137 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "toDigits", 1.0, "", True, True, value_136, True)
        value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_134, value_137, True)
        value_139 = local_t2p_l13_7c5e0b83ce_50
        value_140 = local_t2p_l12_ce5cecb714_45
        value_141 = _Cell(value_140)
        def value_142(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_143 = capture0._value if not capture0._state else capture0.get()
                value_144 = _Cell(value_143)
                return value_142(value_144)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f), (state, capture0,))
        value_145 = value_142(value_141)
        value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "template", 1.0, "", True, True, value_145, True)
        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_139, value_146, True)
        value_148 = local_t2p_l1_135d58562b_2
        value_149 = 1.0
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_149,))
        value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_148, "millisecond", value_150, True)
        value_152 = local_t2p_l1_135d58562b_2
        value_153 = 1000.0
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_153,))
        value_155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_152, "second", value_154, True)
        value_156 = local_t2p_l1_135d58562b_2
        value_157 = local_t2p_l1_135d58562b_2
        value_158 = "second"
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
        value_160 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_157, value_159, True)
        value_161 = 60.0
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_161,))
        value_163 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_160, value_162, True)
        value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_156, "minute", value_163, True)
        value_165 = local_t2p_l1_135d58562b_2
        value_166 = local_t2p_l1_135d58562b_2
        value_167 = "minute"
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
        value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_166, value_168, True)
        value_170 = 60.0
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_170,))
        value_172 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_169, value_171, True)
        value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_165, "hour", value_172, True)
        value_174 = local_t2p_l1_135d58562b_2
        value_175 = local_t2p_l1_135d58562b_2
        value_176 = "hour"
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
        value_178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_175, value_177, True)
        value_179 = 24.0
        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_179,))
        value_181 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_178, value_180, True)
        value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_174, "day", value_181, True)
        value_183 = local_t2p_l1_135d58562b_2
        value_184 = local_t2p_l1_135d58562b_2
        value_185 = "day"
        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
        value_187 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_184, value_186, True)
        value_188 = 7.0
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_188,))
        value_190 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_187, value_189, True)
        value_191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_183, "week", value_190, True)
        value_192 = local_t2p_l2_2f5406a576_4
        value_193 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
        value_194 = _Vector([], 0)
        local_t2p_l14_1e0578a88a_194 = _Cell(value_194)
        value_196 = local_t2p_l14_1e0578a88a_194
        value_197 = value_196
        value_198 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_193, value_197, True)
        local_t2p_l15_c11a0aeb31_198 = value_198
        value_200 = local_t2p_l15_c11a0aeb31_198
        value_201 = "getTimezoneOffset"
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
        value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_200, value_202, True)
        local_t2p_l16_0ee134e0ea_203 = value_203
        value_205 = local_t2p_l15_c11a0aeb31_198
        value_206 = local_t2p_l16_0ee134e0ea_203
        value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_205, value_206, True)
        local_t2p_l17_abcbcd630c_207 = value_207
        value_209 = local_t2p_l17_abcbcd630c_207
        value_210 = local_t2p_l15_c11a0aeb31_198
        value_211 = local_t2p_l16_0ee134e0ea_203
        value_212 = _Vector([], 0)
        local_t2p_l18_8601e4b9fd_212 = _Cell(value_212)
        value_214 = local_t2p_l18_8601e4b9fd_212
        value_215 = value_214
        value_216 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_209, value_210, value_211, value_215, True)
        value_217 = value_216
        value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_192, value_217, True)
        value_219 = local_t2p_l1_135d58562b_2
        value_220 = local_t2p_l5_b0cb50bf84_10
        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220, True)
        value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_219, "setTimezoneOffset", value_221, True)
        value_223 = local_t2p_l1_135d58562b_2
        value_224 = local_t2p_l6_67104717c4_15
        value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224, True)
        value_226 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_223, "getTimezoneOffset", value_225, True)
        value_227 = local_t2p_l1_135d58562b_2
        value_228 = local_t2p_l7_cf2c831fd4_20
        value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228, True)
        value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_227, "getDateNumber", value_229, True)
        value_231 = local_t2p_l1_135d58562b_2
        value_232 = local_t2p_l8_73d7c64049_25
        value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
        value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_231, "fromDateNumber", value_233, True)
        value_235 = local_t2p_l3_4724bf89c3_6
        value_236 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/\\d+(?:\\.\\d+)?/", True)
        value_237 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_236, "source", True)
        value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_235, value_237, True)
        value_239 = local_t2p_l4_683efe3e44_8
        value_240 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_241 = "^"
        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
        value_243 = "w(?:eek(?:s)?)?"
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
        value_245 = _Cell(value_244)
        value_246 = "d(?:ay(?:s)?)?"
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
        value_248 = _Cell(value_247)
        value_249 = "h(?:our(?:s)?)?"
        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
        value_251 = _Cell(value_250)
        value_252 = "m(?:in(?:ute)?(?:s)?)?"
        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
        value_254 = _Cell(value_253)
        value_255 = "s(?:ec(?:ond)?(?:s)?)?"
        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
        value_257 = _Cell(value_256)
        value_258 = _Vector([value_245, value_248, value_251, value_254, value_257], 5)
        local_t2p_l19_4c1a73dcb3_258 = _Cell(value_258)
        value_260 = local_t2p_l19_4c1a73dcb3_258
        value_261 = value_260
        value_262 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_261, True)
        local_t2p_l20_414de710bd_262 = value_262
        value_264 = local_t2p_l20_414de710bd_262
        value_265 = "map"
        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
        value_267 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_264, value_266, True)
        local_t2p_l21_5df930dc86_267 = value_267
        value_269 = local_t2p_l20_414de710bd_262
        value_270 = local_t2p_l21_5df930dc86_267
        value_271 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_269, value_270, True)
        local_t2p_l22_ac72df1520_271 = value_271
        value_273 = local_t2p_l22_ac72df1520_271
        value_274 = local_t2p_l20_414de710bd_262
        value_275 = local_t2p_l21_5df930dc86_267
        value_276 = local_t2p_l3_4724bf89c3_6
        value_277 = _Cell(value_276)
        def value_278(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_279 = capture0._value if not capture0._state else capture0.get()
                value_280 = _Cell(value_279)
                return value_278(value_280)
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f), (state, capture0,))
        value_281 = value_278(value_277)
        value_282 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_281, True)
        value_283 = _Cell(value_282)
        value_284 = _Vector([value_283], 1)
        local_t2p_l23_70c7383ef8_284 = _Cell(value_284)
        value_286 = local_t2p_l23_70c7383ef8_284
        value_287 = value_286
        value_288 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_273, value_274, value_275, value_287, True)
        value_289 = value_288
        local_t2p_l24_80c640f929_289 = value_289
        value_291 = local_t2p_l24_80c640f929_289
        value_292 = "join"
        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
        value_294 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_291, value_293, True)
        local_t2p_l25_e68f9c066f_294 = value_294
        value_296 = local_t2p_l24_80c640f929_289
        value_297 = local_t2p_l25_e68f9c066f_294
        value_298 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_296, value_297, True)
        local_t2p_l26_3953cfda15_298 = value_298
        value_300 = local_t2p_l26_3953cfda15_298
        value_301 = local_t2p_l24_80c640f929_289
        value_302 = local_t2p_l25_e68f9c066f_294
        value_303 = ""
        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
        value_305 = _Cell(value_304)
        value_306 = _Vector([value_305], 1)
        local_t2p_l27_bbe1d21ecf_306 = _Cell(value_306)
        value_308 = local_t2p_l27_bbe1d21ecf_306
        value_309 = value_308
        value_310 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_300, value_301, value_302, value_309, True)
        value_311 = value_310
        value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_311, True)
        value_313 = "$"
        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
        value_315 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_312, value_314, True)
        value_316 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_242, value_315, True)
        value_317 = _Cell(value_316)
        value_318 = _Vector([value_317], 1)
        local_t2p_l28_fa5f01525c_318 = _Cell(value_318)
        value_320 = local_t2p_l28_fa5f01525c_318
        value_321 = value_320
        value_322 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_240, value_321, True)
        value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_239, value_322, True)
        value_324 = local_t2p_l1_135d58562b_2
        value_325 = local_t2p_l9_48b1474cb7_30
        value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325, True)
        value_327 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_324, "parseTime", value_326, True)
        value_328 = local_t2p_l1_135d58562b_2
        value_329 = local_t2p_l10_bfb1783f2d_35
        value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329, True)
        value_331 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_328, "parseDate", value_330, True)
        value_332 = local_t2p_l1_135d58562b_2
        value_333 = local_t2p_l11_3de17e38ad_40
        value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_333, True)
        value_335 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_332, "format", value_334, True)
        value_336 = local_t2p_l1_135d58562b_2
        value_337 = local_t2p_l12_ce5cecb714_45
        value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337, True)
        value_339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_336, "toDigits", value_338, True)
        value_340 = local_t2p_l1_135d58562b_2
        value_341 = local_t2p_l13_7c5e0b83ce_50
        value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341, True)
        value_343 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_340, "template", value_342, True)
        value_344 = local_t2p_l1_135d58562b_2
        value_345 = value_344
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_time_ts_t2p_module_d_a0434a966e(state):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_module_d_a0434a966e"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l29_4c5d1997b2_1 = _Cell(value_1)
        value_3 = local_t2p_l29_4c5d1997b2_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_module_e_69596539c9 = False
def fn_vendor_cosmokit_src_time_ts_t2p_module_e_69596539c9(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_module_e_69596539c9"
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_e_69596539c9, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_e_69596539c9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_e_69596539c9 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927 = False
def fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927(state):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927"
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_time_ts_t2p_export_v_63fd19951f(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_export_v_63fd19951f, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_export_v_63fd19951f), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Time", value_1, "Time_76", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l30_f4b3324412_6 = _Cell(value_6)
        value_8 = local_t2p_l30_f4b3324412_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_time_ts_t2p_module_i_4604b6cfed(state):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_module_i_4604b6cfed"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l31_c45a39a612_1 = _Cell(value_1)
        value_3 = local_t2p_l31_c45a39a612_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_339___52d83f9118 = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_339___52d83f9118(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, local_t2p_l36_817f2a98e4_4, local_t2p_l37_91a9f6584d_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_339___52d83f9118"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l37_91a9f6584d_5 = local_t2p_l37_91a9f6584d_5._value if not local_t2p_l37_91a9f6584d_5._state else local_t2p_l37_91a9f6584d_5.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_339___52d83f9118, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_339___52d83f9118:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_339___52d83f9118 = True
    try:
        value_7 = local_t2p_l37_91a9f6584d_5
        local_t2p_l38_1ba6fabe56_7 = value_7
        value_9 = local_t2p_l32_adacdc6612_0
        value_10 = local_t2p_l38_1ba6fabe56_7
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_10, True)
        value_12 = local_t2p_l38_1ba6fabe56_7
        value_13 = value_12
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0 = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
        local_t2p_l42_cf6373f4d7_3 = local_t2p_l42_cf6373f4d7_3._value if not local_t2p_l42_cf6373f4d7_3._state else local_t2p_l42_cf6373f4d7_3.get()
        local_t2p_l43_afdf41e8b9_4 = local_t2p_l43_afdf41e8b9_4._value if not local_t2p_l43_afdf41e8b9_4._state else local_t2p_l43_afdf41e8b9_4.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_339_a0f6ebf2e0 = True
    try:
        value_6 = local_t2p_l39_f5e4bdac94_0
        value_7 = local_t2p_l43_afdf41e8b9_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l40_8779ef86a9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l41_2e65edf862_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l42_cf6373f4d7_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l43_afdf41e8b9_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_vendor_cosmokit_src_time_ts_t2p_fn_339___52d83f9118(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_426___47c0a3c22e = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_426___47c0a3c22e(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, local_t2p_l48_6e13c3f6c3_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_426___47c0a3c22e"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_426___47c0a3c22e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_426___47c0a3c22e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_426___47c0a3c22e = True
    try:
        value_6 = local_t2p_l44_98e87f3811_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        return value_7
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_time_ts_t2p_call_426_97da427d02(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l52_4223434bf1_3, local_t2p_l53_5fc9cb59f5_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_426_97da427d02"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
        local_t2p_l50_a93244f920_1 = local_t2p_l50_a93244f920_1._value if not local_t2p_l50_a93244f920_1._state else local_t2p_l50_a93244f920_1.get()
        local_t2p_l51_495981ac44_2 = local_t2p_l51_495981ac44_2._value if not local_t2p_l51_495981ac44_2._state else local_t2p_l51_495981ac44_2.get()
        local_t2p_l52_4223434bf1_3 = local_t2p_l52_4223434bf1_3._value if not local_t2p_l52_4223434bf1_3._state else local_t2p_l52_4223434bf1_3.get()
        local_t2p_l53_5fc9cb59f5_4 = local_t2p_l53_5fc9cb59f5_4._value if not local_t2p_l53_5fc9cb59f5_4._state else local_t2p_l53_5fc9cb59f5_4.get()
    try:
        value_6 = local_t2p_l49_dfa465f779_0
        value_7 = local_t2p_l53_5fc9cb59f5_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l50_a93244f920_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l51_495981ac44_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l52_4223434bf1_3
        value_14 = _Cell(value_13)
        value_15 = fn_vendor_cosmokit_src_time_ts_t2p_fn_426___47c0a3c22e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_497___7515e9b1c8 = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_497___7515e9b1c8(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3, local_t2p_l58_6c79e4146d_4, local_t2p_l59_1390630493_5, local_t2p_l60_9f8a8b22eb_6, local_t2p_l61_2f58a2b6a6_7, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_497___7515e9b1c8"
    if not _by_value:
        local_t2p_l54_0591951947_0 = local_t2p_l54_0591951947_0._value if not local_t2p_l54_0591951947_0._state else local_t2p_l54_0591951947_0.get()
        local_t2p_l55_88de113ff7_1 = local_t2p_l55_88de113ff7_1._value if not local_t2p_l55_88de113ff7_1._state else local_t2p_l55_88de113ff7_1.get()
        local_t2p_l60_9f8a8b22eb_6 = local_t2p_l60_9f8a8b22eb_6._value if not local_t2p_l60_9f8a8b22eb_6._state else local_t2p_l60_9f8a8b22eb_6.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_497___7515e9b1c8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_497___7515e9b1c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_497___7515e9b1c8 = True
    try:
        value_9 = local_t2p_l60_9f8a8b22eb_6
        local_t2p_l62_b3013a9588_9 = value_9
        value_11 = local_t2p_l62_b3013a9588_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
            value_16 = _Vector([], 0)
            local_t2p_l63_db453540ac_16 = _Cell(value_16)
            value_18 = local_t2p_l63_db453540ac_16
            value_19 = value_18
            value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_15, value_19, True)
            value_14 = value_20
        else:
            value_21 = local_t2p_l62_b3013a9588_9
            value_14 = value_21
        value_22 = value_14
        local_t2p_l64_adcd6ff785_22 = _Cell(value_22)
        value_24 = local_t2p_l64_adcd6ff785_22._value if not local_t2p_l64_adcd6ff785_22._state else local_t2p_l64_adcd6ff785_22.get()
        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_24, True)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = "number"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_27, value_29, True)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
            value_35 = local_t2p_l64_adcd6ff785_22._value if not local_t2p_l64_adcd6ff785_22._state else local_t2p_l64_adcd6ff785_22.get()
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_36], 1)
            local_t2p_l65_f9c133897b_37 = _Cell(value_37)
            value_39 = local_t2p_l65_f9c133897b_37
            value_40 = value_39
            value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_34, value_40, True)
            local_t2p_l66_5e235f308e_41 = value_41
            value_43 = local_t2p_l66_5e235f308e_41
            local_t2p_l64_adcd6ff785_22._value = value_43
            local_t2p_l64_adcd6ff785_22._state = 0
            value_44 = local_t2p_l66_5e235f308e_41
            value_45 = value_44
            value_46 = value_45
        else:
            pass
        value_47 = local_t2p_l61_2f58a2b6a6_7._value if not local_t2p_l61_2f58a2b6a6_7._state else local_t2p_l61_2f58a2b6a6_7.get()
        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_47, value_48, True)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        if value_52:
            value_53 = local_t2p_l55_88de113ff7_1
            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
            local_t2p_l67_c324e1f797_54 = value_54
            value_56 = local_t2p_l67_c324e1f797_54
            local_t2p_l61_2f58a2b6a6_7._value = value_56
            local_t2p_l61_2f58a2b6a6_7._state = 0
            value_57 = local_t2p_l67_c324e1f797_54
            value_58 = value_57
            value_59 = value_58
        else:
            pass
        value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l68_7c1e8a52bd_60 = value_60
        value_62 = local_t2p_l68_7c1e8a52bd_60
        value_63 = "floor"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
        local_t2p_l69_b7c6e616fa_65 = value_65
        value_67 = local_t2p_l68_7c1e8a52bd_60
        value_68 = local_t2p_l69_b7c6e616fa_65
        value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
        local_t2p_l70_df915044d4_69 = value_69
        value_71 = local_t2p_l70_df915044d4_69
        value_72 = local_t2p_l68_7c1e8a52bd_60
        value_73 = local_t2p_l69_b7c6e616fa_65
        value_74 = local_t2p_l64_adcd6ff785_22._value if not local_t2p_l64_adcd6ff785_22._state else local_t2p_l64_adcd6ff785_22.get()
        local_t2p_l71_410ee583b3_74 = value_74
        value_76 = local_t2p_l71_410ee583b3_74
        value_77 = "valueOf"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
        local_t2p_l72_8a8b358134_79 = value_79
        value_81 = local_t2p_l71_410ee583b3_74
        value_82 = local_t2p_l72_8a8b358134_79
        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
        local_t2p_l73_0c46b7f83c_83 = value_83
        value_85 = local_t2p_l73_0c46b7f83c_83
        value_86 = local_t2p_l71_410ee583b3_74
        value_87 = local_t2p_l72_8a8b358134_79
        value_88 = _Vector([], 0)
        local_t2p_l74_dfd2936577_88 = _Cell(value_88)
        value_90 = local_t2p_l74_dfd2936577_88
        value_91 = value_90
        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_91, True)
        value_93 = value_92
        value_94 = local_t2p_l54_0591951947_0
        value_95 = "minute"
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
        value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_94, value_96, True)
        value_98 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_93, value_97, True)
        value_99 = local_t2p_l61_2f58a2b6a6_7._value if not local_t2p_l61_2f58a2b6a6_7._state else local_t2p_l61_2f58a2b6a6_7.get()
        value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_98, value_99, True)
        value_101 = 1440.0
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_101,))
        value_103 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_100, value_102, True)
        value_104 = _Cell(value_103)
        value_105 = _Vector([value_104], 1)
        local_t2p_l75_8904cfc5f1_105 = _Cell(value_105)
        value_107 = local_t2p_l75_8904cfc5f1_105
        value_108 = value_107
        value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_108, True)
        value_110 = value_109
        return value_110
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_111
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51 = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4, local_t2p_l81_ac80d6242e_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
        local_t2p_l77_93acd82ba8_1 = local_t2p_l77_93acd82ba8_1._value if not local_t2p_l77_93acd82ba8_1._state else local_t2p_l77_93acd82ba8_1.get()
        local_t2p_l78_74f2c69a00_2 = local_t2p_l78_74f2c69a00_2._value if not local_t2p_l78_74f2c69a00_2._state else local_t2p_l78_74f2c69a00_2.get()
        local_t2p_l79_e582939d8a_3 = local_t2p_l79_e582939d8a_3._value if not local_t2p_l79_e582939d8a_3._state else local_t2p_l79_e582939d8a_3.get()
        local_t2p_l80_57d75c6e32_4 = local_t2p_l80_57d75c6e32_4._value if not local_t2p_l80_57d75c6e32_4._state else local_t2p_l80_57d75c6e32_4.get()
        local_t2p_l81_ac80d6242e_5 = local_t2p_l81_ac80d6242e_5._value if not local_t2p_l81_ac80d6242e_5._state else local_t2p_l81_ac80d6242e_5.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_497_269ba7ad51 = True
    try:
        value_7 = local_t2p_l76_7abea40ec6_0
        value_8 = local_t2p_l77_93acd82ba8_1
        value_9 = local_t2p_l81_ac80d6242e_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l78_74f2c69a00_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l79_e582939d8a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l80_57d75c6e32_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l81_ac80d6242e_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l81_ac80d6242e_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = _Cell(value_20)
        value_22 = fn_vendor_cosmokit_src_time_ts_t2p_fn_497___7515e9b1c8(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_762___bb119bbc58 = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_762___bb119bbc58(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6, local_t2p_l89_8ab40717a2_7, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_762___bb119bbc58"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
        local_t2p_l88_53a4f681e3_6 = local_t2p_l88_53a4f681e3_6._value if not local_t2p_l88_53a4f681e3_6._state else local_t2p_l88_53a4f681e3_6.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_762___bb119bbc58, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_762___bb119bbc58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_762___bb119bbc58 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "date", False, True)
        local_t2p_l90_7eadb0def4_9 = value_9
        value_11 = local_t2p_l90_7eadb0def4_9
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
        value_13 = local_t2p_l88_53a4f681e3_6
        value_14 = local_t2p_l82_620cd159b2_0
        value_15 = "day"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_16, True)
        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_13, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l91_73f9084c56_20 = _Cell(value_20)
        value_22 = local_t2p_l91_73f9084c56_20
        value_23 = value_22
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_12, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_24, True)
        value_26 = local_t2p_l89_8ab40717a2_7._value if not local_t2p_l89_8ab40717a2_7._state else local_t2p_l89_8ab40717a2_7.get()
        value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_26, value_27, True)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = local_t2p_l83_8862fa430a_1
            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
            local_t2p_l92_887e886a3b_33 = value_33
            value_35 = local_t2p_l92_887e886a3b_33
            local_t2p_l89_8ab40717a2_7._value = value_35
            local_t2p_l89_8ab40717a2_7._state = 0
            value_36 = local_t2p_l92_887e886a3b_33
            value_37 = value_36
            value_38 = value_37
        else:
            pass
        value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
        value_40 = local_t2p_l90_7eadb0def4_9
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
        value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_41, True)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
        value_45 = local_t2p_l89_8ab40717a2_7._value if not local_t2p_l89_8ab40717a2_7._state else local_t2p_l89_8ab40717a2_7.get()
        value_46 = local_t2p_l82_620cd159b2_0
        value_47 = "minute"
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_46, value_48, True)
        value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_45, value_49, True)
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_44, value_50, True)
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l93_bae8f70828_53 = _Cell(value_53)
        value_55 = local_t2p_l93_bae8f70828_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_39, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3, local_t2p_l98_fb80d8a83a_4, local_t2p_l99_92f082e013_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
        local_t2p_l96_15cb31a92e_2 = local_t2p_l96_15cb31a92e_2._value if not local_t2p_l96_15cb31a92e_2._state else local_t2p_l96_15cb31a92e_2.get()
        local_t2p_l97_710aa6b62f_3 = local_t2p_l97_710aa6b62f_3._value if not local_t2p_l97_710aa6b62f_3._state else local_t2p_l97_710aa6b62f_3.get()
        local_t2p_l98_fb80d8a83a_4 = local_t2p_l98_fb80d8a83a_4._value if not local_t2p_l98_fb80d8a83a_4._state else local_t2p_l98_fb80d8a83a_4.get()
        local_t2p_l99_92f082e013_5 = local_t2p_l99_92f082e013_5._value if not local_t2p_l99_92f082e013_5._state else local_t2p_l99_92f082e013_5.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_762_59b6163b8f = True
    try:
        value_7 = local_t2p_l94_457d2acd90_0
        value_8 = local_t2p_l95_83189293b8_1
        value_9 = local_t2p_l99_92f082e013_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l96_15cb31a92e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l97_710aa6b62f_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l98_fb80d8a83a_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l99_92f082e013_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l99_92f082e013_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = _Cell(value_20)
        value_22 = fn_vendor_cosmokit_src_time_ts_t2p_fn_762___bb119bbc58(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1178__0c77ba139a = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_1178__0c77ba139a(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3, local_t2p_l104_7e36effbcb_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_1178__0c77ba139a"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
        local_t2p_l104_7e36effbcb_4 = local_t2p_l104_7e36effbcb_4._value if not local_t2p_l104_7e36effbcb_4._state else local_t2p_l104_7e36effbcb_4.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1178__0c77ba139a, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1178__0c77ba139a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1178__0c77ba139a = True
    try:
        value_6 = "("
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l100_b145b592de_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_9, True)
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_10, True)
        value_12 = ""
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = local_t2p_l104_7e36effbcb_4
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_14, True)
        value_16 = ")?"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_15, value_17, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_13, value_18, True)
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_11, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, local_t2p_l109_9cb708f1bd_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
        local_t2p_l107_4e12ac27c8_2 = local_t2p_l107_4e12ac27c8_2._value if not local_t2p_l107_4e12ac27c8_2._state else local_t2p_l107_4e12ac27c8_2.get()
        local_t2p_l109_9cb708f1bd_4 = local_t2p_l109_9cb708f1bd_4._value if not local_t2p_l109_9cb708f1bd_4._state else local_t2p_l109_9cb708f1bd_4.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_117_b9b96b270f = True
    try:
        value_6 = local_t2p_l105_94afa48e74_0
        value_7 = local_t2p_l109_9cb708f1bd_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l106_ce297db04e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l107_4e12ac27c8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l109_9cb708f1bd_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_vendor_cosmokit_src_time_ts_t2p_fn_1178__0c77ba139a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1233__d88760de77 = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_1233__d88760de77(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l114_c1b047f1d0_4, local_t2p_l115_7d3eede67d_5, local_t2p_l116_1b5eaeac14_6, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_1233__d88760de77"
    if not _by_value:
        local_t2p_l110_ea352cdc7a_0 = local_t2p_l110_ea352cdc7a_0._value if not local_t2p_l110_ea352cdc7a_0._state else local_t2p_l110_ea352cdc7a_0.get()
        local_t2p_l111_90fcc95819_1 = local_t2p_l111_90fcc95819_1._value if not local_t2p_l111_90fcc95819_1._state else local_t2p_l111_90fcc95819_1.get()
        local_t2p_l116_1b5eaeac14_6 = local_t2p_l116_1b5eaeac14_6._value if not local_t2p_l116_1b5eaeac14_6._state else local_t2p_l116_1b5eaeac14_6.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1233__d88760de77, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1233__d88760de77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1233__d88760de77 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "capture", False, True)
        local_t2p_l117_eddef7ff3e_8 = value_8
        value_10 = local_t2p_l117_eddef7ff3e_8
        value_11 = local_t2p_l111_90fcc95819_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        local_t2p_l118_0f6ac37989_12 = value_12
        value_14 = local_t2p_l118_0f6ac37989_12
        value_15 = "exec"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l119_ee62bc8e3f_17 = value_17
        value_19 = local_t2p_l118_0f6ac37989_12
        value_20 = local_t2p_l119_ee62bc8e3f_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l120_83e9545801_21 = value_21
        value_23 = local_t2p_l120_83e9545801_21
        value_24 = local_t2p_l118_0f6ac37989_12
        value_25 = local_t2p_l119_ee62bc8e3f_17
        value_26 = local_t2p_l116_1b5eaeac14_6
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l121_e79894b9e9_28 = _Cell(value_28)
        value_30 = local_t2p_l121_e79894b9e9_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_31, True)
        value_33 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_33, True)
        value_35 = local_t2p_l117_eddef7ff3e_8
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        value_38 = not (value_37)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = 0.0
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
            return value_43
        else:
            pass
        value_44 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseFloat", True, True)
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_46 = local_t2p_l117_eddef7ff3e_8
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = 1.0
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
        value_50 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_47, value_49, True)
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l122_6062ad4e09_52 = _Cell(value_52)
        value_54 = local_t2p_l122_6062ad4e09_52
        value_55 = value_54
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_44, value_45, value_55, "parseFloat", True, True)
        value_57 = local_t2p_l110_ea352cdc7a_0
        value_58 = "week"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_57, value_59, True)
        value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_56, value_60, True)
        local_t2p_l123_b768544202_61 = value_61
        value_63 = local_t2p_l123_b768544202_61
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_66 = local_t2p_l123_b768544202_61
            value_65 = value_66
        else:
            value_67 = 0.0
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_67,))
            value_65 = value_68
        value_69 = value_65
        value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseFloat", True, True)
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_72 = local_t2p_l117_eddef7ff3e_8
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
        value_74 = 2.0
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
        value_76 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_73, value_75, True)
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_77], 1)
        local_t2p_l124_90f030d837_78 = _Cell(value_78)
        value_80 = local_t2p_l124_90f030d837_78
        value_81 = value_80
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_70, value_71, value_81, "parseFloat", True, True)
        value_83 = local_t2p_l110_ea352cdc7a_0
        value_84 = "day"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_83, value_85, True)
        value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_82, value_86, True)
        local_t2p_l125_dfc203f750_87 = value_87
        value_89 = local_t2p_l125_dfc203f750_87
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_89, True)
        if value_90:
            value_92 = local_t2p_l125_dfc203f750_87
            value_91 = value_92
        else:
            value_93 = 0.0
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_93,))
            value_91 = value_94
        value_95 = value_91
        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_69, value_95, True)
        value_97 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseFloat", True, True)
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_99 = local_t2p_l117_eddef7ff3e_8
        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
        value_101 = 3.0
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_101,))
        value_103 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_100, value_102, True)
        value_104 = _Cell(value_103)
        value_105 = _Vector([value_104], 1)
        local_t2p_l126_a538c967b7_105 = _Cell(value_105)
        value_107 = local_t2p_l126_a538c967b7_105
        value_108 = value_107
        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_97, value_98, value_108, "parseFloat", True, True)
        value_110 = local_t2p_l110_ea352cdc7a_0
        value_111 = "hour"
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        value_113 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_110, value_112, True)
        value_114 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_109, value_113, True)
        local_t2p_l127_ca7e0756c7_114 = value_114
        value_116 = local_t2p_l127_ca7e0756c7_114
        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_116, True)
        if value_117:
            value_119 = local_t2p_l127_ca7e0756c7_114
            value_118 = value_119
        else:
            value_120 = 0.0
            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
            value_118 = value_121
        value_122 = value_118
        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_96, value_122, True)
        value_124 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseFloat", True, True)
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_126 = local_t2p_l117_eddef7ff3e_8
        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
        value_128 = 4.0
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_128,))
        value_130 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_127, value_129, True)
        value_131 = _Cell(value_130)
        value_132 = _Vector([value_131], 1)
        local_t2p_l128_3a025aedb1_132 = _Cell(value_132)
        value_134 = local_t2p_l128_3a025aedb1_132
        value_135 = value_134
        value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_124, value_125, value_135, "parseFloat", True, True)
        value_137 = local_t2p_l110_ea352cdc7a_0
        value_138 = "minute"
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_137, value_139, True)
        value_141 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_136, value_140, True)
        local_t2p_l129_56603719a4_141 = value_141
        value_143 = local_t2p_l129_56603719a4_141
        value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_143, True)
        if value_144:
            value_146 = local_t2p_l129_56603719a4_141
            value_145 = value_146
        else:
            value_147 = 0.0
            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
            value_145 = value_148
        value_149 = value_145
        value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_123, value_149, True)
        value_151 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseFloat", True, True)
        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_153 = local_t2p_l117_eddef7ff3e_8
        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
        value_155 = 5.0
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
        value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_154, value_156, True)
        value_158 = _Cell(value_157)
        value_159 = _Vector([value_158], 1)
        local_t2p_l130_57da4bd172_159 = _Cell(value_159)
        value_161 = local_t2p_l130_57da4bd172_159
        value_162 = value_161
        value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_151, value_152, value_162, "parseFloat", True, True)
        value_164 = local_t2p_l110_ea352cdc7a_0
        value_165 = "second"
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
        value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_164, value_166, True)
        value_168 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_163, value_167, True)
        local_t2p_l131_8161343142_168 = value_168
        value_170 = local_t2p_l131_8161343142_168
        value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_170, True)
        if value_171:
            value_173 = local_t2p_l131_8161343142_168
            value_172 = value_173
        else:
            value_174 = 0.0
            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_174,))
            value_172 = value_175
        value_176 = value_172
        value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_150, value_176, True)
        return value_177
        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_178
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3 = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, local_t2p_l136_ae846fa7aa_4, local_t2p_l137_81d478ef98_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l134_a802cd0be7_2 = local_t2p_l134_a802cd0be7_2._value if not local_t2p_l134_a802cd0be7_2._state else local_t2p_l134_a802cd0be7_2.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
        local_t2p_l136_ae846fa7aa_4 = local_t2p_l136_ae846fa7aa_4._value if not local_t2p_l136_ae846fa7aa_4._state else local_t2p_l136_ae846fa7aa_4.get()
        local_t2p_l137_81d478ef98_5 = local_t2p_l137_81d478ef98_5._value if not local_t2p_l137_81d478ef98_5._state else local_t2p_l137_81d478ef98_5.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_123_cd8f7c39b3 = True
    try:
        value_7 = local_t2p_l132_5f21fb8a24_0
        value_8 = local_t2p_l133_93c8fd8dd5_1
        value_9 = local_t2p_l137_81d478ef98_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l134_a802cd0be7_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l135_096085a258_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l136_ae846fa7aa_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l137_81d478ef98_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = fn_vendor_cosmokit_src_time_ts_t2p_fn_1233__d88760de77(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1586__7f221142ae = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_1586__7f221142ae(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3, local_t2p_l142_7614050236_4, local_t2p_l143_6d81c35155_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_1586__7f221142ae"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1586__7f221142ae, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1586__7f221142ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_1586__7f221142ae = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parsed", False, True)
        local_t2p_l144_afba9a0f90_7 = value_7
        value_9 = local_t2p_l144_afba9a0f90_7
        value_10 = local_t2p_l138_ca7e7b6362_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l143_6d81c35155_5._value if not local_t2p_l143_6d81c35155_5._state else local_t2p_l143_6d81c35155_5.get()
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l145_0cd52f4c23_15 = _Cell(value_15)
        value_17 = local_t2p_l145_0cd52f4c23_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "parseTime", True, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_19, True)
        local_t2p_l146_e0c98ecf34_20 = True
        value_22 = local_t2p_l146_e0c98ecf34_20
        if value_22:
            value_23 = local_t2p_l144_afba9a0f90_7
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
            if value_25:
                local_t2p_l146_e0c98ecf34_20 = False
                value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
                local_t2p_l147_f90dc91665_26 = value_26
                value_28 = local_t2p_l147_f90dc91665_26
                value_29 = "now"
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
                local_t2p_l148_6d4368a803_31 = value_31
                value_33 = local_t2p_l147_f90dc91665_26
                value_34 = local_t2p_l148_6d4368a803_31
                value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
                local_t2p_l149_a3697c3e83_35 = value_35
                value_37 = local_t2p_l149_a3697c3e83_35
                value_38 = local_t2p_l147_f90dc91665_26
                value_39 = local_t2p_l148_6d4368a803_31
                value_40 = _Vector([], 0)
                local_t2p_l150_e87f8ce08f_40 = _Cell(value_40)
                value_42 = local_t2p_l150_e87f8ce08f_40
                value_43 = value_42
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_43, True)
                value_45 = value_44
                value_46 = local_t2p_l144_afba9a0f90_7
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_47, True)
                local_t2p_l151_9fc4f6207a_48 = value_48
                value_50 = local_t2p_l151_9fc4f6207a_48
                local_t2p_l143_6d81c35155_5._value = value_50
                local_t2p_l143_6d81c35155_5._state = 0
                value_51 = local_t2p_l151_9fc4f6207a_48
                value_52 = value_51
                value_53 = value_52
            else:
                pass
        else:
            pass
        value_54 = local_t2p_l146_e0c98ecf34_20
        if value_54:
            value_55 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^\\d{1,2}(:\\d{1,2}){1,2}$/", True)
            local_t2p_l152_3241db987f_55 = value_55
            value_57 = local_t2p_l152_3241db987f_55
            value_58 = "test"
            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
            value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
            local_t2p_l153_32630c5be0_60 = value_60
            value_62 = local_t2p_l152_3241db987f_55
            value_63 = local_t2p_l153_32630c5be0_60
            value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
            local_t2p_l154_d6377fcd0c_64 = value_64
            value_66 = local_t2p_l154_d6377fcd0c_64
            value_67 = local_t2p_l152_3241db987f_55
            value_68 = local_t2p_l153_32630c5be0_60
            value_69 = local_t2p_l143_6d81c35155_5._value if not local_t2p_l143_6d81c35155_5._state else local_t2p_l143_6d81c35155_5.get()
            value_70 = _Cell(value_69)
            value_71 = _Vector([value_70], 1)
            local_t2p_l155_a896252f35_71 = _Cell(value_71)
            value_73 = local_t2p_l155_a896252f35_71
            value_74 = value_73
            value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_74, True)
            value_76 = value_75
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
            if value_77:
                local_t2p_l146_e0c98ecf34_20 = False
                value_78 = ""
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
                value_81 = _Vector([], 0)
                local_t2p_l156_cfe87aebb9_81 = _Cell(value_81)
                value_83 = local_t2p_l156_cfe87aebb9_81
                value_84 = value_83
                value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_80, value_84, True)
                local_t2p_l157_50fb04dc1b_85 = value_85
                value_87 = local_t2p_l157_50fb04dc1b_85
                value_88 = "toLocaleDateString"
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_87, value_89, True)
                local_t2p_l158_d72a5b5a82_90 = value_90
                value_92 = local_t2p_l157_50fb04dc1b_85
                value_93 = local_t2p_l158_d72a5b5a82_90
                value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_92, value_93, True)
                local_t2p_l159_6525af1b89_94 = value_94
                value_96 = local_t2p_l159_6525af1b89_94
                value_97 = local_t2p_l157_50fb04dc1b_85
                value_98 = local_t2p_l158_d72a5b5a82_90
                value_99 = _Vector([], 0)
                local_t2p_l160_dba3228c45_99 = _Cell(value_99)
                value_101 = local_t2p_l160_dba3228c45_99
                value_102 = value_101
                value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_96, value_97, value_98, value_102, True)
                value_104 = value_103
                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_104, True)
                value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_79, value_105, True)
                value_107 = "-"
                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                value_109 = local_t2p_l143_6d81c35155_5._value if not local_t2p_l143_6d81c35155_5._state else local_t2p_l143_6d81c35155_5.get()
                value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_109, True)
                value_111 = ""
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_110, value_112, True)
                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_108, value_113, True)
                value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_106, value_114, True)
                local_t2p_l161_56399994a4_115 = value_115
                value_117 = local_t2p_l161_56399994a4_115
                local_t2p_l143_6d81c35155_5._value = value_117
                local_t2p_l143_6d81c35155_5._state = 0
                value_118 = local_t2p_l161_56399994a4_115
                value_119 = value_118
                value_120 = value_119
            else:
                pass
        else:
            pass
        value_121 = local_t2p_l146_e0c98ecf34_20
        if value_121:
            value_122 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^\\d{1,2}-\\d{1,2}-\\d{1,2}(:\\d{1,2}){1,2}$/", True)
            local_t2p_l162_8080691cd2_122 = value_122
            value_124 = local_t2p_l162_8080691cd2_122
            value_125 = "test"
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
            value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_124, value_126, True)
            local_t2p_l163_2b47db7f96_127 = value_127
            value_129 = local_t2p_l162_8080691cd2_122
            value_130 = local_t2p_l163_2b47db7f96_127
            value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_129, value_130, True)
            local_t2p_l164_eedf7b2887_131 = value_131
            value_133 = local_t2p_l164_eedf7b2887_131
            value_134 = local_t2p_l162_8080691cd2_122
            value_135 = local_t2p_l163_2b47db7f96_127
            value_136 = local_t2p_l143_6d81c35155_5._value if not local_t2p_l143_6d81c35155_5._state else local_t2p_l143_6d81c35155_5.get()
            value_137 = _Cell(value_136)
            value_138 = _Vector([value_137], 1)
            local_t2p_l165_e9f40e69ab_138 = _Cell(value_138)
            value_140 = local_t2p_l165_e9f40e69ab_138
            value_141 = value_140
            value_142 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_133, value_134, value_135, value_141, True)
            value_143 = value_142
            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_143, True)
            if value_144:
                local_t2p_l146_e0c98ecf34_20 = False
                value_145 = ""
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                value_147 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
                value_148 = _Vector([], 0)
                local_t2p_l166_17780fbaaa_148 = _Cell(value_148)
                value_150 = local_t2p_l166_17780fbaaa_148
                value_151 = value_150
                value_152 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_147, value_151, True)
                local_t2p_l167_539316a31d_152 = value_152
                value_154 = local_t2p_l167_539316a31d_152
                value_155 = "getFullYear"
                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                value_157 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_154, value_156, True)
                local_t2p_l168_b0cb593167_157 = value_157
                value_159 = local_t2p_l167_539316a31d_152
                value_160 = local_t2p_l168_b0cb593167_157
                value_161 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_159, value_160, True)
                local_t2p_l169_cfb1510321_161 = value_161
                value_163 = local_t2p_l169_cfb1510321_161
                value_164 = local_t2p_l167_539316a31d_152
                value_165 = local_t2p_l168_b0cb593167_157
                value_166 = _Vector([], 0)
                local_t2p_l170_ee05324780_166 = _Cell(value_166)
                value_168 = local_t2p_l170_ee05324780_166
                value_169 = value_168
                value_170 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_163, value_164, value_165, value_169, True)
                value_171 = value_170
                value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_171, True)
                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_146, value_172, True)
                value_174 = "-"
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                value_176 = local_t2p_l143_6d81c35155_5._value if not local_t2p_l143_6d81c35155_5._state else local_t2p_l143_6d81c35155_5.get()
                value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_176, True)
                value_178 = ""
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_177, value_179, True)
                value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_175, value_180, True)
                value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_173, value_181, True)
                local_t2p_l171_a234491217_182 = value_182
                value_184 = local_t2p_l171_a234491217_182
                local_t2p_l143_6d81c35155_5._value = value_184
                local_t2p_l143_6d81c35155_5._state = 0
                value_185 = local_t2p_l171_a234491217_182
                value_186 = value_185
                value_187 = value_186
            else:
                pass
        else:
            pass
        value_188 = local_t2p_l143_6d81c35155_5._value if not local_t2p_l143_6d81c35155_5._state else local_t2p_l143_6d81c35155_5.get()
        value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_188, True)
        if value_189:
            value_191 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
            value_192 = local_t2p_l143_6d81c35155_5._value if not local_t2p_l143_6d81c35155_5._state else local_t2p_l143_6d81c35155_5.get()
            value_193 = _Cell(value_192)
            value_194 = _Vector([value_193], 1)
            local_t2p_l172_329f1406cf_194 = _Cell(value_194)
            value_196 = local_t2p_l172_329f1406cf_194
            value_197 = value_196
            value_198 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_191, value_197, True)
            value_190 = value_198
        else:
            value_199 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
            value_200 = _Vector([], 0)
            local_t2p_l173_06567c6827_200 = _Cell(value_200)
            value_202 = local_t2p_l173_06567c6827_200
            value_203 = value_202
            value_204 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_199, value_203, True)
            value_190 = value_204
        return value_190
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_205
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041 = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041"
    if not _by_value:
        local_t2p_l174_40543aba3e_0 = local_t2p_l174_40543aba3e_0._value if not local_t2p_l174_40543aba3e_0._state else local_t2p_l174_40543aba3e_0.get()
        local_t2p_l175_9a4619eb6b_1 = local_t2p_l175_9a4619eb6b_1._value if not local_t2p_l175_9a4619eb6b_1._state else local_t2p_l175_9a4619eb6b_1.get()
        local_t2p_l176_e12fe5541c_2 = local_t2p_l176_e12fe5541c_2._value if not local_t2p_l176_e12fe5541c_2._state else local_t2p_l176_e12fe5541c_2.get()
        local_t2p_l177_6943ff4e80_3 = local_t2p_l177_6943ff4e80_3._value if not local_t2p_l177_6943ff4e80_3._state else local_t2p_l177_6943ff4e80_3.get()
        local_t2p_l178_3fae759af4_4 = local_t2p_l178_3fae759af4_4._value if not local_t2p_l178_3fae759af4_4._state else local_t2p_l178_3fae759af4_4.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_158_0def31d041 = True
    try:
        value_6 = local_t2p_l174_40543aba3e_0
        value_7 = local_t2p_l178_3fae759af4_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l175_9a4619eb6b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l176_e12fe5541c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l177_6943ff4e80_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l178_3fae759af4_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = _Cell(value_16)
        value_18 = fn_vendor_cosmokit_src_time_ts_t2p_fn_1586__7f221142ae(state, value_6, value_8, value_10, value_12, value_14, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2017__99cd7bd7df = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_2017__99cd7bd7df(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_2017__99cd7bd7df"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l184_b59a86a168_5 = local_t2p_l184_b59a86a168_5._value if not local_t2p_l184_b59a86a168_5._state else local_t2p_l184_b59a86a168_5.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2017__99cd7bd7df, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2017__99cd7bd7df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2017__99cd7bd7df = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "abs", False, True)
        local_t2p_l185_cf50a3ed13_7 = value_7
        value_9 = local_t2p_l185_cf50a3ed13_7
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l186_9ff616a9ae_10 = value_10
        value_12 = local_t2p_l186_9ff616a9ae_10
        value_13 = "abs"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l187_a8ac76b31e_15 = value_15
        value_17 = local_t2p_l186_9ff616a9ae_10
        value_18 = local_t2p_l187_a8ac76b31e_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l188_42f5e9db0d_19 = value_19
        value_21 = local_t2p_l188_42f5e9db0d_19
        value_22 = local_t2p_l186_9ff616a9ae_10
        value_23 = local_t2p_l187_a8ac76b31e_15
        value_24 = local_t2p_l184_b59a86a168_5
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l189_8a5c294126_26 = _Cell(value_26)
        value_28 = local_t2p_l189_8a5c294126_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_29, True)
        value_31 = value_30
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_31, True)
        local_t2p_l190_f685e4f0ec_32 = True
        value_34 = local_t2p_l190_f685e4f0ec_32
        if value_34:
            value_35 = local_t2p_l185_cf50a3ed13_7
            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
            value_37 = local_t2p_l179_3f91bb9e57_0
            value_38 = "day"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_39, True)
            value_41 = local_t2p_l179_3f91bb9e57_0
            value_42 = "hour"
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
            value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_41, value_43, True)
            value_45 = 2.0
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
            value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_44, value_46, True)
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_40, value_47, True)
            value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_36, value_48, "Ge", True)
            value_50 = value_49
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
            if value_52:
                local_t2p_l190_f685e4f0ec_32 = False
                value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                local_t2p_l191_cb775d94fb_53 = value_53
                value_55 = local_t2p_l191_cb775d94fb_53
                value_56 = "round"
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
                local_t2p_l192_b4c235048b_58 = value_58
                value_60 = local_t2p_l191_cb775d94fb_53
                value_61 = local_t2p_l192_b4c235048b_58
                value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
                local_t2p_l193_447a231ebb_62 = value_62
                value_64 = local_t2p_l193_447a231ebb_62
                value_65 = local_t2p_l191_cb775d94fb_53
                value_66 = local_t2p_l192_b4c235048b_58
                value_67 = local_t2p_l184_b59a86a168_5
                value_68 = local_t2p_l179_3f91bb9e57_0
                value_69 = "day"
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_68, value_70, True)
                value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_67, value_71, True)
                value_73 = _Cell(value_72)
                value_74 = _Vector([value_73], 1)
                local_t2p_l194_cfeac37c04_74 = _Cell(value_74)
                value_76 = local_t2p_l194_cfeac37c04_74
                value_77 = value_76
                value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_77, True)
                value_79 = value_78
                value_80 = "d"
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_79, value_81, True)
                return value_82
            else:
                pass
        else:
            pass
        value_83 = local_t2p_l190_f685e4f0ec_32
        if value_83:
            value_84 = local_t2p_l185_cf50a3ed13_7
            value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84, True)
            value_86 = local_t2p_l179_3f91bb9e57_0
            value_87 = "hour"
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
            value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_86, value_88, True)
            value_90 = local_t2p_l179_3f91bb9e57_0
            value_91 = "minute"
            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
            value_93 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_90, value_92, True)
            value_94 = 2.0
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_94,))
            value_96 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_93, value_95, True)
            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_89, value_96, True)
            value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_85, value_97, "Ge", True)
            value_99 = value_98
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_100, True)
            if value_101:
                local_t2p_l190_f685e4f0ec_32 = False
                value_102 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                local_t2p_l195_c327a541d6_102 = value_102
                value_104 = local_t2p_l195_c327a541d6_102
                value_105 = "round"
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_104, value_106, True)
                local_t2p_l196_c7afb23433_107 = value_107
                value_109 = local_t2p_l195_c327a541d6_102
                value_110 = local_t2p_l196_c7afb23433_107
                value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_109, value_110, True)
                local_t2p_l197_205f8a75d2_111 = value_111
                value_113 = local_t2p_l197_205f8a75d2_111
                value_114 = local_t2p_l195_c327a541d6_102
                value_115 = local_t2p_l196_c7afb23433_107
                value_116 = local_t2p_l184_b59a86a168_5
                value_117 = local_t2p_l179_3f91bb9e57_0
                value_118 = "hour"
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                value_120 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_117, value_119, True)
                value_121 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_116, value_120, True)
                value_122 = _Cell(value_121)
                value_123 = _Vector([value_122], 1)
                local_t2p_l198_da5bf2b888_123 = _Cell(value_123)
                value_125 = local_t2p_l198_da5bf2b888_123
                value_126 = value_125
                value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_113, value_114, value_115, value_126, True)
                value_128 = value_127
                value_129 = "h"
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_128, value_130, True)
                return value_131
            else:
                pass
        else:
            pass
        value_132 = local_t2p_l190_f685e4f0ec_32
        if value_132:
            value_133 = local_t2p_l185_cf50a3ed13_7
            value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
            value_135 = local_t2p_l179_3f91bb9e57_0
            value_136 = "minute"
            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
            value_138 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_135, value_137, True)
            value_139 = local_t2p_l179_3f91bb9e57_0
            value_140 = "second"
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
            value_142 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_139, value_141, True)
            value_143 = 2.0
            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_143,))
            value_145 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_142, value_144, True)
            value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_138, value_145, True)
            value_147 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_134, value_146, "Ge", True)
            value_148 = value_147
            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
            value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_149, True)
            if value_150:
                local_t2p_l190_f685e4f0ec_32 = False
                value_151 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                local_t2p_l199_7c77063e68_151 = value_151
                value_153 = local_t2p_l199_7c77063e68_151
                value_154 = "round"
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_153, value_155, True)
                local_t2p_l200_41909c15b8_156 = value_156
                value_158 = local_t2p_l199_7c77063e68_151
                value_159 = local_t2p_l200_41909c15b8_156
                value_160 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_158, value_159, True)
                local_t2p_l201_6cec617665_160 = value_160
                value_162 = local_t2p_l201_6cec617665_160
                value_163 = local_t2p_l199_7c77063e68_151
                value_164 = local_t2p_l200_41909c15b8_156
                value_165 = local_t2p_l184_b59a86a168_5
                value_166 = local_t2p_l179_3f91bb9e57_0
                value_167 = "minute"
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_166, value_168, True)
                value_170 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_165, value_169, True)
                value_171 = _Cell(value_170)
                value_172 = _Vector([value_171], 1)
                local_t2p_l202_29620d5fd4_172 = _Cell(value_172)
                value_174 = local_t2p_l202_29620d5fd4_172
                value_175 = value_174
                value_176 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_162, value_163, value_164, value_175, True)
                value_177 = value_176
                value_178 = "m"
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_177, value_179, True)
                return value_180
            else:
                pass
        else:
            pass
        value_181 = local_t2p_l190_f685e4f0ec_32
        if value_181:
            value_182 = local_t2p_l185_cf50a3ed13_7
            value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182, True)
            value_184 = local_t2p_l179_3f91bb9e57_0
            value_185 = "second"
            value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
            value_187 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_184, value_186, True)
            value_188 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_183, value_187, "Ge", True)
            value_189 = value_188
            value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_189,))
            value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_190, True)
            if value_191:
                local_t2p_l190_f685e4f0ec_32 = False
                value_192 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                local_t2p_l203_4e0e49947a_192 = value_192
                value_194 = local_t2p_l203_4e0e49947a_192
                value_195 = "round"
                value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_194, value_196, True)
                local_t2p_l204_5d2babe075_197 = value_197
                value_199 = local_t2p_l203_4e0e49947a_192
                value_200 = local_t2p_l204_5d2babe075_197
                value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_199, value_200, True)
                local_t2p_l205_1523613f66_201 = value_201
                value_203 = local_t2p_l205_1523613f66_201
                value_204 = local_t2p_l203_4e0e49947a_192
                value_205 = local_t2p_l204_5d2babe075_197
                value_206 = local_t2p_l184_b59a86a168_5
                value_207 = local_t2p_l179_3f91bb9e57_0
                value_208 = "second"
                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                value_210 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_207, value_209, True)
                value_211 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_206, value_210, True)
                value_212 = _Cell(value_211)
                value_213 = _Vector([value_212], 1)
                local_t2p_l206_5d7f623191_213 = _Cell(value_213)
                value_215 = local_t2p_l206_5d7f623191_213
                value_216 = value_215
                value_217 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_203, value_204, value_205, value_216, True)
                value_218 = value_217
                value_219 = "s"
                value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_218, value_220, True)
                return value_221
            else:
                pass
        else:
            pass
        value_222 = local_t2p_l184_b59a86a168_5
        value_223 = "ms"
        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
        value_225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_222, value_224, True)
        return value_225
        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_226
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd(state, local_t2p_l207_f203ca8f52_0, local_t2p_l208_22c452a454_1, local_t2p_l209_724b6680cc_2, local_t2p_l210_0f00f135c2_3, local_t2p_l211_804722c2e7_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd"
    if not _by_value:
        local_t2p_l207_f203ca8f52_0 = local_t2p_l207_f203ca8f52_0._value if not local_t2p_l207_f203ca8f52_0._state else local_t2p_l207_f203ca8f52_0.get()
        local_t2p_l208_22c452a454_1 = local_t2p_l208_22c452a454_1._value if not local_t2p_l208_22c452a454_1._state else local_t2p_l208_22c452a454_1.get()
        local_t2p_l209_724b6680cc_2 = local_t2p_l209_724b6680cc_2._value if not local_t2p_l209_724b6680cc_2._state else local_t2p_l209_724b6680cc_2.get()
        local_t2p_l210_0f00f135c2_3 = local_t2p_l210_0f00f135c2_3._value if not local_t2p_l210_0f00f135c2_3._state else local_t2p_l210_0f00f135c2_3.get()
        local_t2p_l211_804722c2e7_4 = local_t2p_l211_804722c2e7_4._value if not local_t2p_l211_804722c2e7_4._state else local_t2p_l211_804722c2e7_4.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_201_243bf342cd = True
    try:
        value_6 = local_t2p_l207_f203ca8f52_0
        value_7 = local_t2p_l211_804722c2e7_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l208_22c452a454_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l209_724b6680cc_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l210_0f00f135c2_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l211_804722c2e7_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_vendor_cosmokit_src_time_ts_t2p_fn_2017__99cd7bd7df(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2437__eefd12ea1e = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_2437__eefd12ea1e(state, local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2, local_t2p_l215_d22d0faa12_3, local_t2p_l216_8c17a7d239_4, local_t2p_l217_b4ca42f6f8_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_2437__eefd12ea1e"
    if not _by_value:
        local_t2p_l216_8c17a7d239_4 = local_t2p_l216_8c17a7d239_4._value if not local_t2p_l216_8c17a7d239_4._state else local_t2p_l216_8c17a7d239_4.get()
        local_t2p_l217_b4ca42f6f8_5 = local_t2p_l217_b4ca42f6f8_5._value if not local_t2p_l217_b4ca42f6f8_5._state else local_t2p_l217_b4ca42f6f8_5.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2437__eefd12ea1e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2437__eefd12ea1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2437__eefd12ea1e = True
    try:
        value_7 = local_t2p_l217_b4ca42f6f8_5
        local_t2p_l218_d0778f7314_7 = value_7
        value_9 = local_t2p_l218_d0778f7314_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = 2.0
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
            value_12 = value_14
        else:
            value_15 = local_t2p_l218_d0778f7314_7
            value_12 = value_15
        value_16 = value_12
        local_t2p_l219_02df5149c4_16 = value_16
        value_18 = local_t2p_l216_8c17a7d239_4
        local_t2p_l220_e44eb8cb0e_18 = value_18
        value_20 = local_t2p_l220_e44eb8cb0e_18
        value_21 = "toString"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
        local_t2p_l221_d6c300ab65_23 = value_23
        value_25 = local_t2p_l220_e44eb8cb0e_18
        value_26 = local_t2p_l221_d6c300ab65_23
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
        local_t2p_l222_6f0d581dde_27 = value_27
        value_29 = local_t2p_l222_6f0d581dde_27
        value_30 = local_t2p_l220_e44eb8cb0e_18
        value_31 = local_t2p_l221_d6c300ab65_23
        value_32 = _Vector([], 0)
        local_t2p_l223_5ab93ccfa9_32 = _Cell(value_32)
        value_34 = local_t2p_l223_5ab93ccfa9_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_35, True)
        value_37 = value_36
        local_t2p_l224_cf6aece5de_37 = value_37
        value_39 = local_t2p_l224_cf6aece5de_37
        value_40 = "padStart"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l225_a8efe57cb0_42 = value_42
        value_44 = local_t2p_l224_cf6aece5de_37
        value_45 = local_t2p_l225_a8efe57cb0_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l226_6c9e9c148d_46 = value_46
        value_48 = local_t2p_l226_6c9e9c148d_46
        value_49 = local_t2p_l224_cf6aece5de_37
        value_50 = local_t2p_l225_a8efe57cb0_42
        value_51 = local_t2p_l219_02df5149c4_16
        value_52 = _Cell(value_51)
        value_53 = "0"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = _Cell(value_54)
        value_56 = _Vector([value_52, value_55], 2)
        local_t2p_l227_2d4d13c241_56 = _Cell(value_56)
        value_58 = local_t2p_l227_2d4d13c241_56
        value_59 = value_58
        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_59, True)
        value_61 = value_60
        return value_61
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_62
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c(state, local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1, local_t2p_l230_8e22a7c75d_2, local_t2p_l231_a364d5672e_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c"
    if not _by_value:
        local_t2p_l228_6a7fb1bc94_0 = local_t2p_l228_6a7fb1bc94_0._value if not local_t2p_l228_6a7fb1bc94_0._state else local_t2p_l228_6a7fb1bc94_0.get()
        local_t2p_l229_5aaa784563_1 = local_t2p_l229_5aaa784563_1._value if not local_t2p_l229_5aaa784563_1._state else local_t2p_l229_5aaa784563_1.get()
        local_t2p_l230_8e22a7c75d_2 = local_t2p_l230_8e22a7c75d_2._value if not local_t2p_l230_8e22a7c75d_2._state else local_t2p_l230_8e22a7c75d_2.get()
        local_t2p_l231_a364d5672e_3 = local_t2p_l231_a364d5672e_3._value if not local_t2p_l231_a364d5672e_3._state else local_t2p_l231_a364d5672e_3.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_243_c393bf9d0c = True
    try:
        value_5 = local_t2p_l231_a364d5672e_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l228_6a7fb1bc94_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l229_5aaa784563_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l230_8e22a7c75d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l231_a364d5672e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l231_a364d5672e_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = fn_vendor_cosmokit_src_time_ts_t2p_fn_2437__eefd12ea1e(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2550__d80c46720e = False
def fn_vendor_cosmokit_src_time_ts_t2p_fn_2550__d80c46720e(state, local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l235_26c22d455c_3, local_t2p_l236_fe30b3e5b5_4, local_t2p_l237_c486ecb3d7_5, local_t2p_l238_82cc8a8f4f_6, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_fn_2550__d80c46720e"
    if not _by_value:
        local_t2p_l232_30d45adcf1_0 = local_t2p_l232_30d45adcf1_0._value if not local_t2p_l232_30d45adcf1_0._state else local_t2p_l232_30d45adcf1_0.get()
        local_t2p_l237_c486ecb3d7_5 = local_t2p_l237_c486ecb3d7_5._value if not local_t2p_l237_c486ecb3d7_5._state else local_t2p_l237_c486ecb3d7_5.get()
        local_t2p_l238_82cc8a8f4f_6 = local_t2p_l238_82cc8a8f4f_6._value if not local_t2p_l238_82cc8a8f4f_6._state else local_t2p_l238_82cc8a8f4f_6.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2550__d80c46720e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2550__d80c46720e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_fn_2550__d80c46720e = True
    try:
        value_8 = local_t2p_l238_82cc8a8f4f_6
        local_t2p_l239_4a1fc9c484_8 = value_8
        value_10 = local_t2p_l239_4a1fc9c484_8
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
        if value_12:
            value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
            value_15 = _Vector([], 0)
            local_t2p_l240_b2de68daa3_15 = _Cell(value_15)
            value_17 = local_t2p_l240_b2de68daa3_15
            value_18 = value_17
            value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_14, value_18, True)
            value_13 = value_19
        else:
            value_20 = local_t2p_l239_4a1fc9c484_8
            value_13 = value_20
        value_21 = value_13
        local_t2p_l241_ea025e53d8_21 = value_21
        def value_23():
            nonlocal local_t2p_l232_30d45adcf1_0, local_t2p_l237_c486ecb3d7_5, local_t2p_l238_82cc8a8f4f_6
            value_24 = local_t2p_l237_c486ecb3d7_5
            local_t2p_l242_b6edf2537f_24 = value_24
            value_26 = local_t2p_l242_b6edf2537f_24
            value_27 = "replace"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
            local_t2p_l243_ca8ea9adc4_29 = value_29
            value_31 = local_t2p_l242_b6edf2537f_24
            value_32 = local_t2p_l243_ca8ea9adc4_29
            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
            local_t2p_l244_a1c0e986e2_33 = value_33
            value_35 = local_t2p_l244_a1c0e986e2_33
            value_36 = local_t2p_l242_b6edf2537f_24
            value_37 = local_t2p_l243_ca8ea9adc4_29
            value_38 = "yyyy"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_40 = _Cell(value_39)
            value_41 = local_t2p_l241_ea025e53d8_21
            local_t2p_l245_2dbae27358_41 = value_41
            value_43 = local_t2p_l245_2dbae27358_41
            value_44 = "getFullYear"
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
            local_t2p_l246_0cb76d6b74_46 = value_46
            value_48 = local_t2p_l245_2dbae27358_41
            value_49 = local_t2p_l246_0cb76d6b74_46
            value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
            local_t2p_l247_8ba40fafca_50 = value_50
            value_52 = local_t2p_l247_8ba40fafca_50
            value_53 = local_t2p_l245_2dbae27358_41
            value_54 = local_t2p_l246_0cb76d6b74_46
            value_55 = _Vector([], 0)
            local_t2p_l248_babe08786a_55 = _Cell(value_55)
            value_57 = local_t2p_l248_babe08786a_55
            value_58 = value_57
            value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_58, True)
            value_60 = value_59
            local_t2p_l249_fdaedc4341_60 = value_60
            value_62 = local_t2p_l249_fdaedc4341_60
            value_63 = "toString"
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
            local_t2p_l250_56655f14ae_65 = value_65
            value_67 = local_t2p_l249_fdaedc4341_60
            value_68 = local_t2p_l250_56655f14ae_65
            value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
            local_t2p_l251_ee109d0e5e_69 = value_69
            value_71 = local_t2p_l251_ee109d0e5e_69
            value_72 = local_t2p_l249_fdaedc4341_60
            value_73 = local_t2p_l250_56655f14ae_65
            value_74 = _Vector([], 0)
            local_t2p_l252_8ef0626be3_74 = _Cell(value_74)
            value_76 = local_t2p_l252_8ef0626be3_74
            value_77 = value_76
            value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_77, True)
            value_79 = value_78
            value_80 = _Cell(value_79)
            value_81 = _Vector([value_40, value_80], 2)
            local_t2p_l253_976a7ba71d_81 = _Cell(value_81)
            value_83 = local_t2p_l253_976a7ba71d_81
            value_84 = value_83
            value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_84, True)
            value_86 = value_85
            local_t2p_l254_9eb1c5a67d_86 = value_86
            value_88 = local_t2p_l254_9eb1c5a67d_86
            value_89 = "replace"
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
            value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_88, value_90, True)
            local_t2p_l255_f3b5395029_91 = value_91
            value_93 = local_t2p_l254_9eb1c5a67d_86
            value_94 = local_t2p_l255_f3b5395029_91
            value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_93, value_94, True)
            local_t2p_l256_f6bd75e590_95 = value_95
            value_97 = local_t2p_l256_f6bd75e590_95
            value_98 = local_t2p_l254_9eb1c5a67d_86
            value_99 = local_t2p_l255_f3b5395029_91
            value_100 = "yy"
            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
            value_102 = _Cell(value_101)
            value_103 = local_t2p_l241_ea025e53d8_21
            local_t2p_l257_5f50f1db47_103 = value_103
            value_105 = local_t2p_l257_5f50f1db47_103
            value_106 = "getFullYear"
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
            value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_105, value_107, True)
            local_t2p_l258_e93f55970c_108 = value_108
            value_110 = local_t2p_l257_5f50f1db47_103
            value_111 = local_t2p_l258_e93f55970c_108
            value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_110, value_111, True)
            local_t2p_l259_a965fa378c_112 = value_112
            value_114 = local_t2p_l259_a965fa378c_112
            value_115 = local_t2p_l257_5f50f1db47_103
            value_116 = local_t2p_l258_e93f55970c_108
            value_117 = _Vector([], 0)
            local_t2p_l260_14554628c3_117 = _Cell(value_117)
            value_119 = local_t2p_l260_14554628c3_117
            value_120 = value_119
            value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_114, value_115, value_116, value_120, True)
            value_122 = value_121
            local_t2p_l261_2cf8e99793_122 = value_122
            value_124 = local_t2p_l261_2cf8e99793_122
            value_125 = "toString"
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
            value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_124, value_126, True)
            local_t2p_l262_1a84a42345_127 = value_127
            value_129 = local_t2p_l261_2cf8e99793_122
            value_130 = local_t2p_l262_1a84a42345_127
            value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_129, value_130, True)
            local_t2p_l263_8a9df07565_131 = value_131
            value_133 = local_t2p_l263_8a9df07565_131
            value_134 = local_t2p_l261_2cf8e99793_122
            value_135 = local_t2p_l262_1a84a42345_127
            value_136 = _Vector([], 0)
            local_t2p_l264_f5e4a8caf5_136 = _Cell(value_136)
            value_138 = local_t2p_l264_f5e4a8caf5_136
            value_139 = value_138
            value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_133, value_134, value_135, value_139, True)
            value_141 = value_140
            local_t2p_l265_b22032509d_141 = value_141
            value_143 = local_t2p_l265_b22032509d_141
            value_144 = "slice"
            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
            value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_143, value_145, True)
            local_t2p_l266_fee92970db_146 = value_146
            value_148 = local_t2p_l265_b22032509d_141
            value_149 = local_t2p_l266_fee92970db_146
            value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_148, value_149, True)
            local_t2p_l267_652bd99482_150 = value_150
            value_152 = local_t2p_l267_652bd99482_150
            value_153 = local_t2p_l265_b22032509d_141
            value_154 = local_t2p_l266_fee92970db_146
            value_155 = 2.0
            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
            value_157 = _Cell(value_156)
            value_158 = _Vector([value_157], 1)
            local_t2p_l268_7121389634_158 = _Cell(value_158)
            value_160 = local_t2p_l268_7121389634_158
            value_161 = value_160
            value_162 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_152, value_153, value_154, value_161, True)
            value_163 = value_162
            value_164 = _Cell(value_163)
            value_165 = _Vector([value_102, value_164], 2)
            local_t2p_l269_2fffba3d24_165 = _Cell(value_165)
            value_167 = local_t2p_l269_2fffba3d24_165
            value_168 = value_167
            value_169 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_98, value_99, value_168, True)
            value_170 = value_169
            return value_170
        value_171 = value_23()
        local_t2p_l270_e75ef8568a_171 = value_171
        value_173 = local_t2p_l270_e75ef8568a_171
        value_174 = "replace"
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
        value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_173, value_175, True)
        local_t2p_l271_bf8de92c10_176 = value_176
        value_178 = local_t2p_l270_e75ef8568a_171
        value_179 = local_t2p_l271_bf8de92c10_176
        value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_178, value_179, True)
        local_t2p_l272_de3e04135b_180 = value_180
        value_182 = local_t2p_l272_de3e04135b_180
        value_183 = local_t2p_l270_e75ef8568a_171
        value_184 = local_t2p_l271_bf8de92c10_176
        value_185 = "MM"
        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
        value_187 = _Cell(value_186)
        value_188 = local_t2p_l232_30d45adcf1_0
        value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_191():
            nonlocal local_t2p_l232_30d45adcf1_0, local_t2p_l237_c486ecb3d7_5, local_t2p_l238_82cc8a8f4f_6
            value_192 = local_t2p_l241_ea025e53d8_21
            local_t2p_l273_599ca134c8_192 = value_192
            value_194 = local_t2p_l273_599ca134c8_192
            value_195 = "getMonth"
            value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
            value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_194, value_196, True)
            local_t2p_l274_814c01004e_197 = value_197
            value_199 = local_t2p_l273_599ca134c8_192
            value_200 = local_t2p_l274_814c01004e_197
            value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_199, value_200, True)
            local_t2p_l275_13f950b6f8_201 = value_201
            value_203 = local_t2p_l275_13f950b6f8_201
            value_204 = local_t2p_l273_599ca134c8_192
            value_205 = local_t2p_l274_814c01004e_197
            value_206 = _Vector([], 0)
            local_t2p_l276_55f02fefb6_206 = _Cell(value_206)
            value_208 = local_t2p_l276_55f02fefb6_206
            value_209 = value_208
            value_210 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_203, value_204, value_205, value_209, True)
            value_211 = value_210
            value_212 = 1.0
            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_212,))
            value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_211, value_213, True)
            value_215 = _Cell(value_214)
            value_216 = _Vector([value_215], 1)
            local_t2p_l277_0aa4415d08_216 = _Cell(value_216)
            value_218 = local_t2p_l277_0aa4415d08_216
            value_219 = value_218
            return value_219
        value_220 = value_191()
        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_189, value_190, value_220, "toDigits", True, True)
        value_222 = _Cell(value_221)
        value_223 = _Vector([value_187, value_222], 2)
        local_t2p_l278_ed361bf816_223 = _Cell(value_223)
        value_225 = local_t2p_l278_ed361bf816_223
        value_226 = value_225
        value_227 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_182, value_183, value_184, value_226, True)
        value_228 = value_227
        local_t2p_l279_6d31a1df08_228 = value_228
        value_230 = local_t2p_l279_6d31a1df08_228
        value_231 = "replace"
        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
        value_233 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_230, value_232, True)
        local_t2p_l280_ccb2842d97_233 = value_233
        value_235 = local_t2p_l279_6d31a1df08_228
        value_236 = local_t2p_l280_ccb2842d97_233
        value_237 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_235, value_236, True)
        local_t2p_l281_864fd093f5_237 = value_237
        value_239 = local_t2p_l281_864fd093f5_237
        value_240 = local_t2p_l279_6d31a1df08_228
        value_241 = local_t2p_l280_ccb2842d97_233
        value_242 = "dd"
        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
        value_244 = _Cell(value_243)
        value_245 = local_t2p_l232_30d45adcf1_0
        value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_245, True)
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_248():
            nonlocal local_t2p_l232_30d45adcf1_0, local_t2p_l237_c486ecb3d7_5, local_t2p_l238_82cc8a8f4f_6
            value_249 = local_t2p_l241_ea025e53d8_21
            local_t2p_l282_eccd916f33_249 = value_249
            value_251 = local_t2p_l282_eccd916f33_249
            value_252 = "getDate"
            value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
            value_254 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_251, value_253, True)
            local_t2p_l283_a60f7df81f_254 = value_254
            value_256 = local_t2p_l282_eccd916f33_249
            value_257 = local_t2p_l283_a60f7df81f_254
            value_258 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_256, value_257, True)
            local_t2p_l284_dfa7d30a39_258 = value_258
            value_260 = local_t2p_l284_dfa7d30a39_258
            value_261 = local_t2p_l282_eccd916f33_249
            value_262 = local_t2p_l283_a60f7df81f_254
            value_263 = _Vector([], 0)
            local_t2p_l285_2425caa580_263 = _Cell(value_263)
            value_265 = local_t2p_l285_2425caa580_263
            value_266 = value_265
            value_267 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_260, value_261, value_262, value_266, True)
            value_268 = value_267
            return value_268
        value_269 = value_248()
        value_270 = _Cell(value_269)
        value_271 = _Vector([value_270], 1)
        local_t2p_l286_8dc26dbca8_271 = _Cell(value_271)
        value_273 = local_t2p_l286_8dc26dbca8_271
        value_274 = value_273
        value_275 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_246, value_247, value_274, "toDigits", True, True)
        value_276 = _Cell(value_275)
        value_277 = _Vector([value_244, value_276], 2)
        local_t2p_l287_01dde00aec_277 = _Cell(value_277)
        value_279 = local_t2p_l287_01dde00aec_277
        value_280 = value_279
        value_281 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_239, value_240, value_241, value_280, True)
        value_282 = value_281
        local_t2p_l288_8122bdc4d3_282 = value_282
        value_284 = local_t2p_l288_8122bdc4d3_282
        value_285 = "replace"
        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
        value_287 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_284, value_286, True)
        local_t2p_l289_4cb4af9464_287 = value_287
        value_289 = local_t2p_l288_8122bdc4d3_282
        value_290 = local_t2p_l289_4cb4af9464_287
        value_291 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_289, value_290, True)
        local_t2p_l290_3751000242_291 = value_291
        value_293 = local_t2p_l290_3751000242_291
        value_294 = local_t2p_l288_8122bdc4d3_282
        value_295 = local_t2p_l289_4cb4af9464_287
        value_296 = "hh"
        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
        value_298 = _Cell(value_297)
        value_299 = local_t2p_l232_30d45adcf1_0
        value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299, True)
        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_302 = local_t2p_l241_ea025e53d8_21
        local_t2p_l291_5809a249c8_302 = value_302
        value_304 = local_t2p_l291_5809a249c8_302
        value_305 = "getHours"
        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
        value_307 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_304, value_306, True)
        local_t2p_l292_88a9b18506_307 = value_307
        value_309 = local_t2p_l291_5809a249c8_302
        value_310 = local_t2p_l292_88a9b18506_307
        value_311 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_309, value_310, True)
        local_t2p_l293_f687b2b006_311 = value_311
        value_313 = local_t2p_l293_f687b2b006_311
        value_314 = local_t2p_l291_5809a249c8_302
        value_315 = local_t2p_l292_88a9b18506_307
        def value_316():
            nonlocal local_t2p_l232_30d45adcf1_0, local_t2p_l237_c486ecb3d7_5, local_t2p_l238_82cc8a8f4f_6
            value_317 = _Vector([], 0)
            local_t2p_l294_45012bf809_317 = _Cell(value_317)
            value_319 = local_t2p_l294_45012bf809_317
            value_320 = value_319
            return value_320
        value_321 = value_316()
        value_322 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_313, value_314, value_315, value_321, True)
        value_323 = value_322
        value_324 = _Cell(value_323)
        value_325 = _Vector([value_324], 1)
        local_t2p_l295_2000fa4f39_325 = _Cell(value_325)
        value_327 = local_t2p_l295_2000fa4f39_325
        value_328 = value_327
        value_329 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_300, value_301, value_328, "toDigits", True, True)
        value_330 = _Cell(value_329)
        value_331 = _Vector([value_298, value_330], 2)
        local_t2p_l296_e9b6d1fa5b_331 = _Cell(value_331)
        value_333 = local_t2p_l296_e9b6d1fa5b_331
        value_334 = value_333
        value_335 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_293, value_294, value_295, value_334, True)
        value_336 = value_335
        local_t2p_l297_2848b409cc_336 = value_336
        value_338 = local_t2p_l297_2848b409cc_336
        value_339 = "replace"
        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_339,))
        value_341 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_338, value_340, True)
        local_t2p_l298_485020c907_341 = value_341
        value_343 = local_t2p_l297_2848b409cc_336
        value_344 = local_t2p_l298_485020c907_341
        value_345 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_343, value_344, True)
        local_t2p_l299_75376850f1_345 = value_345
        value_347 = local_t2p_l299_75376850f1_345
        value_348 = local_t2p_l297_2848b409cc_336
        value_349 = local_t2p_l298_485020c907_341
        value_350 = "mm"
        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_350,))
        value_352 = _Cell(value_351)
        value_353 = local_t2p_l232_30d45adcf1_0
        value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353, True)
        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_356 = local_t2p_l241_ea025e53d8_21
        local_t2p_l300_5837fcac6d_356 = value_356
        value_358 = local_t2p_l300_5837fcac6d_356
        value_359 = "getMinutes"
        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
        value_361 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_358, value_360, True)
        local_t2p_l301_ffbfeb1fe0_361 = value_361
        value_363 = local_t2p_l300_5837fcac6d_356
        value_364 = local_t2p_l301_ffbfeb1fe0_361
        value_365 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_363, value_364, True)
        local_t2p_l302_10e8864d93_365 = value_365
        value_367 = local_t2p_l302_10e8864d93_365
        value_368 = local_t2p_l300_5837fcac6d_356
        value_369 = local_t2p_l301_ffbfeb1fe0_361
        value_370 = _Vector([], 0)
        local_t2p_l303_3e82642130_370 = _Cell(value_370)
        value_372 = local_t2p_l303_3e82642130_370
        value_373 = value_372
        value_374 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_367, value_368, value_369, value_373, True)
        value_375 = value_374
        value_376 = _Cell(value_375)
        value_377 = _Vector([value_376], 1)
        local_t2p_l304_f7bf752b09_377 = _Cell(value_377)
        value_379 = local_t2p_l304_f7bf752b09_377
        value_380 = value_379
        value_381 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_354, value_355, value_380, "toDigits", True, True)
        value_382 = _Cell(value_381)
        value_383 = _Vector([value_352, value_382], 2)
        local_t2p_l305_b60955803d_383 = _Cell(value_383)
        value_385 = local_t2p_l305_b60955803d_383
        value_386 = value_385
        value_387 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_347, value_348, value_349, value_386, True)
        value_388 = value_387
        local_t2p_l306_e215249c92_388 = value_388
        value_390 = local_t2p_l306_e215249c92_388
        value_391 = "replace"
        value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
        value_393 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_390, value_392, True)
        local_t2p_l307_165bfd6498_393 = value_393
        value_395 = local_t2p_l306_e215249c92_388
        value_396 = local_t2p_l307_165bfd6498_393
        value_397 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_395, value_396, True)
        local_t2p_l308_3e54626ab3_397 = value_397
        value_399 = local_t2p_l308_3e54626ab3_397
        value_400 = local_t2p_l306_e215249c92_388
        value_401 = local_t2p_l307_165bfd6498_393
        value_402 = "ss"
        value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
        value_404 = _Cell(value_403)
        value_405 = local_t2p_l232_30d45adcf1_0
        value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405, True)
        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_408 = local_t2p_l241_ea025e53d8_21
        local_t2p_l309_1a90556cb8_408 = value_408
        value_410 = local_t2p_l309_1a90556cb8_408
        value_411 = "getSeconds"
        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
        value_413 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_410, value_412, True)
        local_t2p_l310_3975a271aa_413 = value_413
        value_415 = local_t2p_l309_1a90556cb8_408
        value_416 = local_t2p_l310_3975a271aa_413
        value_417 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_415, value_416, True)
        local_t2p_l311_53ad2dc0e0_417 = value_417
        value_419 = local_t2p_l311_53ad2dc0e0_417
        value_420 = local_t2p_l309_1a90556cb8_408
        value_421 = local_t2p_l310_3975a271aa_413
        value_422 = _Vector([], 0)
        local_t2p_l312_ab6f8b126c_422 = _Cell(value_422)
        value_424 = local_t2p_l312_ab6f8b126c_422
        value_425 = value_424
        value_426 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_419, value_420, value_421, value_425, True)
        value_427 = value_426
        value_428 = _Cell(value_427)
        value_429 = _Vector([value_428], 1)
        local_t2p_l313_f74b5ddcdd_429 = _Cell(value_429)
        value_431 = local_t2p_l313_f74b5ddcdd_429
        value_432 = value_431
        value_433 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_406, value_407, value_432, "toDigits", True, True)
        value_434 = _Cell(value_433)
        value_435 = _Vector([value_404, value_434], 2)
        local_t2p_l314_1c638b37ab_435 = _Cell(value_435)
        value_437 = local_t2p_l314_1c638b37ab_435
        value_438 = value_437
        value_439 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_399, value_400, value_401, value_438, True)
        value_440 = value_439
        local_t2p_l315_124c45f2b1_440 = value_440
        value_442 = local_t2p_l315_124c45f2b1_440
        value_443 = "replace"
        value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
        value_445 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_442, value_444, True)
        local_t2p_l316_152145f1e3_445 = value_445
        value_447 = local_t2p_l315_124c45f2b1_440
        value_448 = local_t2p_l316_152145f1e3_445
        value_449 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_447, value_448, True)
        local_t2p_l317_421895d534_449 = value_449
        value_451 = local_t2p_l317_421895d534_449
        value_452 = local_t2p_l315_124c45f2b1_440
        value_453 = local_t2p_l316_152145f1e3_445
        value_454 = "SSS"
        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
        value_456 = _Cell(value_455)
        value_457 = local_t2p_l232_30d45adcf1_0
        value_458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_457, True)
        value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_460 = local_t2p_l241_ea025e53d8_21
        local_t2p_l318_9016ab678c_460 = value_460
        value_462 = local_t2p_l318_9016ab678c_460
        value_463 = "getMilliseconds"
        value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
        value_465 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_462, value_464, True)
        local_t2p_l319_55f9447d0a_465 = value_465
        value_467 = local_t2p_l318_9016ab678c_460
        value_468 = local_t2p_l319_55f9447d0a_465
        value_469 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_467, value_468, True)
        local_t2p_l320_011cf9de93_469 = value_469
        value_471 = local_t2p_l320_011cf9de93_469
        value_472 = local_t2p_l318_9016ab678c_460
        value_473 = local_t2p_l319_55f9447d0a_465
        value_474 = _Vector([], 0)
        local_t2p_l321_fbd27d887b_474 = _Cell(value_474)
        value_476 = local_t2p_l321_fbd27d887b_474
        value_477 = value_476
        value_478 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_471, value_472, value_473, value_477, True)
        value_479 = value_478
        value_480 = _Cell(value_479)
        value_481 = 3.0
        value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_481,))
        value_483 = _Cell(value_482)
        value_484 = _Vector([value_480, value_483], 2)
        local_t2p_l322_de35ee4485_484 = _Cell(value_484)
        value_486 = local_t2p_l322_de35ee4485_484
        value_487 = value_486
        value_488 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_458, value_459, value_487, "toDigits", True, True)
        value_489 = _Cell(value_488)
        value_490 = _Vector([value_456, value_489], 2)
        local_t2p_l323_ed570822ba_490 = _Cell(value_490)
        value_492 = local_t2p_l323_ed570822ba_490
        value_493 = value_492
        value_494 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_451, value_452, value_453, value_493, True)
        value_495 = value_494
        return value_495
        value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_496
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f = False
def fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f(state, local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, local_t2p_l327_e6eb69a503_3, local_t2p_l328_670452ffce_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f"
    if not _by_value:
        local_t2p_l324_b4cf9a5979_0 = local_t2p_l324_b4cf9a5979_0._value if not local_t2p_l324_b4cf9a5979_0._state else local_t2p_l324_b4cf9a5979_0.get()
        local_t2p_l325_70cef00322_1 = local_t2p_l325_70cef00322_1._value if not local_t2p_l325_70cef00322_1._state else local_t2p_l325_70cef00322_1.get()
        local_t2p_l326_c078a6d1d4_2 = local_t2p_l326_c078a6d1d4_2._value if not local_t2p_l326_c078a6d1d4_2._state else local_t2p_l326_c078a6d1d4_2.get()
        local_t2p_l327_e6eb69a503_3 = local_t2p_l327_e6eb69a503_3._value if not local_t2p_l327_e6eb69a503_3._state else local_t2p_l327_e6eb69a503_3.get()
        local_t2p_l328_670452ffce_4 = local_t2p_l328_670452ffce_4._value if not local_t2p_l328_670452ffce_4._state else local_t2p_l328_670452ffce_4.get()
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_call_255_f4a5df958f = True
    try:
        value_6 = local_t2p_l324_b4cf9a5979_0
        value_7 = local_t2p_l328_670452ffce_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l325_70cef00322_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l326_c078a6d1d4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l327_e6eb69a503_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l328_670452ffce_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l328_670452ffce_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = fn_vendor_cosmokit_src_time_ts_t2p_fn_2550__d80c46720e(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_time_ts_t2p_module_r_bef83d36a3(state):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_module_r_bef83d36a3"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_vendor_cosmokit_src_time_ts_t2p_export_v_63fd19951f(state):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_export_v_63fd19951f"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_time_ts_Time_76____824ce94807
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_time_ts__initializat_dcb939931a = False
def fn_vendor_cosmokit_src_time_ts__initializat_dcb939931a(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_time_ts__initializat_dcb939931a"
    global _linked_fn_vendor_cosmokit_src_time_ts__initializat_dcb939931a, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts__initializat_dcb939931a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts__initializat_dcb939931a = True
    try:
        value_1 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_time_ts_t2p_module_d_a0434a966e(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_module_d_a0434a966e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_module_d_a0434a966e), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_module_b_60fda90692), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_module_e_231e643927), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cosmokit_src_time_ts_t2p_module_i_4604b6cfed(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cosmokit_src_time_ts_t2p_module_i_4604b6cfed, invoke, clone, state._function_code(fn_vendor_cosmokit_src_time_ts_t2p_module_i_4604b6cfed), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cosmokit/src/time.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_Time_76___in_0e3aee2928 = False
def fn_vendor_cosmokit_src_time_ts_Time_76___in_0e3aee2928(state):
    "Generated function: fn_vendor_cosmokit_src_time_ts_Time_76___in_0e3aee2928"
    global _linked_fn_vendor_cosmokit_src_time_ts_Time_76___in_0e3aee2928, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts_Time_76___in_0e3aee2928:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts_Time_76___in_0e3aee2928 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "Time", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_time_ts_t2p_module_r_9b0efe8bfa = False
def fn_vendor_cosmokit_src_time_ts_t2p_module_r_9b0efe8bfa(state):
    "Generated function: fn_vendor_cosmokit_src_time_ts_t2p_module_r_9b0efe8bfa"
    global _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_r_9b0efe8bfa, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_r_9b0efe8bfa:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_time_ts_t2p_module_r_9b0efe8bfa = True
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

def fn_vendor_cosmokit_src_time_ts__initializat_226e0f0fad(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_time_ts__initializat_226e0f0fad"
    try:
        value_1 = fn_vendor_cosmokit_src_time_ts__initializat_dcb939931a(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
