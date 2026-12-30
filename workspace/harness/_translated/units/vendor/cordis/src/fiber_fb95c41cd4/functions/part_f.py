# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b, unit_065c0f55de4e, unit_11ed6c08da3e, unit_232313f05355, unit_46d50e75275d, unit_4d00454b338b, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_5af20307eeeb, unit_5bbac5f8a3a6, unit_60fbd6d9aa40, unit_73e301235121, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0a667bbea49, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_adc6ddd27694, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_f12dc68dab1e, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b = True
    try:
        value_1 = state.global_vendor_cordis_src_fiber_ts_kValidationEr_f38983d647
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l86_e42fdd540d_2 = value_2
        value_4 = local_t2p_l86_e42fdd540d_2
        value_5 = "for"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_4, value_6, True)
        local_t2p_l87_b8501ed3b0_7 = value_7
        value_9 = local_t2p_l86_e42fdd540d_2
        value_10 = local_t2p_l87_b8501ed3b0_7
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_9, value_10, True)
        local_t2p_l88_53a4f681e3_11 = value_11
        value_13 = local_t2p_l88_53a4f681e3_11
        value_14 = local_t2p_l86_e42fdd540d_2
        value_15 = local_t2p_l87_b8501ed3b0_7
        value_16 = "ValidationError"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l89_8ab40717a2_19 = _Cell(value_19)
        value_21 = local_t2p_l89_8ab40717a2_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_22, True)
        value_24 = value_23
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_24, True)
        value_26 = state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ValidationError", False, True)
        local_t2p_l90_7eadb0def4_27 = value_27
        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
        local_t2p_l91_73f9084c56_29 = value_29
        value_31 = local_t2p_l90_7eadb0def4_27
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l91_73f9084c56_29
        value_34 = _Cell(value_33)
        def value_35(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                value_38 = capture1._value if not capture1._state else capture1.get()
                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                value_40 = _Cell(value_39)
                return value_35(value_37, value_40)
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8), (state, capture0, capture1,))
        value_41 = value_35(value_32, value_34)
        value_42 = local_t2p_l91_73f9084c56_29
        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "ValidationError", value_41, value_42, True)
        local_t2p_l92_887e886a3b_43 = value_43
        value_45 = local_t2p_l92_887e886a3b_43
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "prototype", True)
        local_t2p_l93_bae8f70828_46 = value_46
        value_48 = local_t2p_l92_887e886a3b_43
        value_49 = local_t2p_l90_7eadb0def4_27
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l91_73f9084c56_29
        value_52 = _Cell(value_51)
        def value_53(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_54 = capture0._value if not capture0._state else capture0.get()
                value_55 = _Cell(value_54)
                value_56 = capture1._value if not capture1._state else capture1.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                return value_53(value_55, value_58)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732), (state, capture0, capture1,))
        value_59 = value_53(value_50, value_52)
        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "is", 1.0, value_59, True)
        value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_48, "is", value_60, True)
        value_62 = local_t2p_l92_887e886a3b_43
        value_63 = local_t2p_l90_7eadb0def4_27
        value_64 = _Cell(value_63)
        value_65 = local_t2p_l91_73f9084c56_29
        value_66 = _Cell(value_65)
        def value_67(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                value_70 = capture1._value if not capture1._state else capture1.get()
                value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                value_72 = _Cell(value_71)
                return value_67(value_69, value_72)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654), (state, capture0, capture1,))
        value_73 = value_67(value_64, value_66)
        value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "normalizePath", 0.0, value_73, True)
        value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_62, "normalizePath", value_74, True)
        value_76 = local_t2p_l92_887e886a3b_43
        value_77 = local_t2p_l90_7eadb0def4_27
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l91_73f9084c56_29
        value_80 = _Cell(value_79)
        def value_81(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_82 = capture0._value if not capture0._state else capture0.get()
                value_83 = _Cell(value_82)
                value_84 = capture1._value if not capture1._state else capture1.get()
                value_85 = _storage._copy_e18b50ad06c684(value_84, True)
                value_86 = _Cell(value_85)
                return value_81(value_83, value_86)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403), (state, capture0, capture1,))
        value_87 = value_81(value_78, value_80)
        value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "formatPath", 1.0, value_87, True)
        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_76, "formatPath", value_88, True)
        value_90 = local_t2p_l90_7eadb0def4_27
        value_91 = local_t2p_l92_887e886a3b_43
        value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_91, True)
        value_93 = local_t2p_l92_887e886a3b_43
        value_94 = value_93
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_94, True)
        value_96 = unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_top_2321__b022e44a5a(state)
        local_t2p_l94_457d2acd90_96 = value_96
        value_98 = state.global_vendor_cordis_src_fiber_ts_effectInertia_15fe4518b4
        value_98 = value_98._value if not value_98._state else value_98.get()
        value_99 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakMap", True, True)
        value_100 = _Vector([], 0)
        local_t2p_l95_83189293b8_100 = _Cell(value_100)
        value_102 = local_t2p_l95_83189293b8_100
        value_103 = value_102
        value_104 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_99, value_103, True)
        value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_104, True)
        value_106 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f
        value_106 = value_106._value if not value_106._state else value_106.get()
        value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "FiberError", False, True)
        local_t2p_l96_15cb31a92e_107 = value_107
        value_109 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        local_t2p_l97_710aa6b62f_109 = value_109
        value_111 = local_t2p_l96_15cb31a92e_107
        value_112 = _Cell(value_111)
        value_113 = local_t2p_l97_710aa6b62f_109
        value_114 = _Cell(value_113)
        def value_115(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_116 = capture0._value if not capture0._state else capture0.get()
                value_117 = _Cell(value_116)
                value_118 = capture1._value if not capture1._state else capture1.get()
                value_119 = _storage._copy_e18b50ad06c684(value_118, True)
                value_120 = _Cell(value_119)
                return value_115(value_117, value_120)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_6fbde71534), (state, capture0, capture1,))
        value_121 = value_115(value_112, value_114)
        value_122 = local_t2p_l97_710aa6b62f_109
        value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "FiberError", value_121, value_122, True)
        local_t2p_l98_fb80d8a83a_123 = value_123
        value_125 = local_t2p_l98_fb80d8a83a_123
        value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_125, "prototype", True)
        local_t2p_l99_92f082e013_126 = value_126
        value_128 = local_t2p_l96_15cb31a92e_107
        value_129 = local_t2p_l98_fb80d8a83a_123
        value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_128, value_129, True)
        value_131 = local_t2p_l98_fb80d8a83a_123
        local_t2p_l100_b145b592de_131 = value_131
        value_133 = local_t2p_l98_fb80d8a83a_123
        def value_134():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_134()
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d), (state, ))
        value_135 = value_134()
        value_136 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_fiber_ts:5964", "defineError", 2.0, "", True, True, value_135, True)
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_138 = local_t2p_l100_b145b592de_131
        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "prototype", True)
        value_140 = _Cell(value_139)
        value_141 = "FiberError"
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
        value_143 = _Cell(value_142)
        value_144 = _Vector([value_140, value_143], 2)
        local_t2p_l101_11840e347f_144 = _Cell(value_144)
        value_146 = local_t2p_l101_11840e347f_144
        value_147 = value_146
        value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_136, value_137, value_147, "defineError", True, True)
        value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_133, "is", value_148, True)
        value_150 = local_t2p_l98_fb80d8a83a_123
        value_151 = value_150
        value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_151, True)
        value_153 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f
        value_153 = value_153._value if not value_153._state else value_153.get()
        value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_153, "FiberError", True)
        local_t2p_l102_cfdbf1cea5_154 = value_154
        value_156 = local_t2p_l102_cfdbf1cea5_154
        value_157 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l103_c6600a5705_157 = value_157
        value_159 = local_t2p_l103_c6600a5705_157
        value_160 = "fiber is not live"
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
        value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "NOT_LIVE", value_161, True)
        value_163 = local_t2p_l103_c6600a5705_157
        value_164 = "fiber has been disposed"
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
        value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_163, "DISPOSED", value_165, True)
        value_167 = local_t2p_l103_c6600a5705_157
        value_168 = value_167
        value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_156, "messages", value_168, True)
        value_170 = None
        local_t2p_l104_7e36effbcb_170 = value_170
        value_172 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
        value_172 = value_172._value if not value_172._state else value_172.get()
        value_173 = "__INACTIVE__"
        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
        value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_172, value_174, True)
        value_176 = state.global_vendor_cordis_src_fiber_ts_Fiber_7216____ba61acbb0e
        value_176 = value_176._value if not value_176._state else value_176.get()
        value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Fiber", False, True)
        local_t2p_l105_94afa48e74_177 = value_177
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l106_ce297db04e_179 = value_179
        value_181 = local_t2p_l105_94afa48e74_177
        value_182 = _Cell(value_181)
        def value_183(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_184 = capture0._value if not capture0._state else capture0.get()
                value_185 = _Cell(value_184)
                return value_183(value_185)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_construct_40bf2526d8), (state, capture0,))
        value_186 = value_183(value_182)
        value_187 = local_t2p_l106_ce297db04e_179
        value_188 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Fiber", value_186, value_187, True)
        local_t2p_l107_4e12ac27c8_188 = value_188
        value_190 = local_t2p_l107_4e12ac27c8_188
        value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, "prototype", True)
        local_t2p_l108_d9cd7b3475_191 = value_191
        value_193 = local_t2p_l108_d9cd7b3475_191
        value_194 = local_t2p_l105_94afa48e74_177
        value_195 = _Cell(value_194)
        def value_196(capture0):
            def invoke(argument1, argument2):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_197 = capture0._value if not capture0._state else capture0.get()
                value_198 = _Cell(value_197)
                return value_196(value_198)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1247_b28d259ca0), (state, capture0,))
        value_199 = value_196(value_195)
        value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_199, True)
        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_193, "name", value_200, value_201, False, True)
        value_203 = local_t2p_l108_d9cd7b3475_191
        value_204 = local_t2p_l105_94afa48e74_177
        value_205 = _Cell(value_204)
        def value_206(capture0):
            def invoke(argument1, argument2):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_207 = capture0._value if not capture0._state else capture0.get()
                value_208 = _Cell(value_207)
                return value_206(value_208)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea), (state, capture0,))
        value_209 = value_206(value_205)
        value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_209, True)
        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_212 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_203, "isLive", value_210, value_211, False, True)
        value_213 = local_t2p_l108_d9cd7b3475_191
        value_214 = local_t2p_l105_94afa48e74_177
        value_215 = _Cell(value_214)
        def value_216(capture0):
            def invoke(argument1, argument2):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_217 = capture0._value if not capture0._state else capture0.get()
                value_218 = _Cell(value_217)
                return value_216(value_218)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1292_3a198e1c00), (state, capture0,))
        value_219 = value_216(value_215)
        value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_219, True)
        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_222 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_213, "isReady", value_220, value_221, False, True)
        value_223 = local_t2p_l108_d9cd7b3475_191
        value_224 = local_t2p_l105_94afa48e74_177
        value_225 = _Cell(value_224)
        def value_226(capture0):
            def invoke(argument1, argument2):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_227 = capture0._value if not capture0._state else capture0.get()
                value_228 = _Cell(value_227)
                return value_226(value_228)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246), (state, capture0,))
        value_229 = value_226(value_225)
        value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_229, True)
        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_223, "isDisposed", value_230, value_231, False, True)
        value_233 = local_t2p_l108_d9cd7b3475_191
        value_234 = local_t2p_l105_94afa48e74_177
        value_235 = _Cell(value_234)
        def value_236(capture0):
            def invoke(argument1, argument2):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_237 = capture0._value if not capture0._state else capture0.get()
                value_238 = _Cell(value_237)
                return value_236(value_238)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c), (state, capture0,))
        value_239 = value_236(value_235)
        value_240 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_239, True)
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_242 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_233, "uid", value_240, value_241, False, True)
        value_243 = local_t2p_l108_d9cd7b3475_191
        value_244 = local_t2p_l105_94afa48e74_177
        value_245 = _Cell(value_244)
        def value_246(capture0):
            def invoke(argument1, argument2):
                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_247 = capture0._value if not capture0._state else capture0.get()
                value_248 = _Cell(value_247)
                return value_246(value_248)
            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1342_9dee1feb74), (state, capture0,))
        value_249 = value_246(value_245)
        value_250 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "assertLive", 0.0, value_249, True)
        value_251 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_243, "assertLive", value_250, True)
        value_252 = local_t2p_l108_d9cd7b3475_191
        value_253 = local_t2p_l105_94afa48e74_177
        value_254 = _Cell(value_253)
        def value_255(capture0):
            def invoke(argument1, argument2):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_256 = capture0._value if not capture0._state else capture0.get()
                value_257 = _Cell(value_256)
                return value_255(value_257)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1359_9983977965), (state, capture0,))
        value_258 = value_255(value_254)
        value_259 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "assertActive", 0.0, value_258, True)
        value_260 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_252, "assertActive", value_259, True)
        value_261 = local_t2p_l108_d9cd7b3475_191
        value_262 = local_t2p_l105_94afa48e74_177
        value_263 = _Cell(value_262)
        def value_264(capture0):
            def invoke(argument1, argument2):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_265 = capture0._value if not capture0._state else capture0.get()
                value_266 = _Cell(value_265)
                return value_264(value_266)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85), (state, capture0,))
        value_267 = value_264(value_263)
        value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_267, True)
        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_270 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_261, "signal", value_268, value_269, False, True)
        value_271 = local_t2p_l108_d9cd7b3475_191
        value_272 = local_t2p_l105_94afa48e74_177
        value_273 = _Cell(value_272)
        def value_274(capture0):
            def invoke(argument1, argument2):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_275 = capture0._value if not capture0._state else capture0.get()
                value_276 = _Cell(value_275)
                return value_274(value_276)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c), (state, capture0,))
        value_277 = value_274(value_273)
        value_278 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "task", 1.0, value_277, True)
        value_279 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_271, "task", value_278, True)
        value_280 = local_t2p_l108_d9cd7b3475_191
        value_281 = local_t2p_l105_94afa48e74_177
        value_282 = _Cell(value_281)
        def value_283(capture0):
            def invoke(argument1, argument2):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_284 = capture0._value if not capture0._state else capture0.get()
                value_285 = _Cell(value_284)
                return value_283(value_285)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef), (state, capture0,))
        value_286 = value_283(value_282)
        value_287 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_execute", 1.0, value_286, True)
        value_288 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_280, "_execute", value_287, True)
        value_289 = local_t2p_l108_d9cd7b3475_191
        value_290 = local_t2p_l105_94afa48e74_177
        value_291 = _Cell(value_290)
        def value_292(capture0):
            def invoke(argument1, argument2):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_293 = capture0._value if not capture0._state else capture0.get()
                value_294 = _Cell(value_293)
                return value_292(value_294)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797), (state, capture0,))
        value_295 = value_292(value_291)
        value_296 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "effect", 1.0, value_295, True)
        value_297 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_289, "effect", value_296, True)
        value_298 = local_t2p_l108_d9cd7b3475_191
        value_299 = local_t2p_l105_94afa48e74_177
        value_300 = _Cell(value_299)
        def value_301(capture0):
            def invoke(argument1, argument2):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_302 = capture0._value if not capture0._state else capture0.get()
                value_303 = _Cell(value_302)
                return value_301(value_303)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece), (state, capture0,))
        value_304 = value_301(value_300)
        value_305 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "getEffects", 0.0, value_304, True)
        value_306 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_298, "getEffects", value_305, True)
        value_307 = local_t2p_l108_d9cd7b3475_191
        value_308 = local_t2p_l105_94afa48e74_177
        value_309 = _Cell(value_308)
        def value_310(capture0):
            def invoke(argument1, argument2):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_311 = capture0._value if not capture0._state else capture0.get()
                value_312 = _Cell(value_311)
                return value_310(value_312)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb), (state, capture0,))
        value_313 = value_310(value_309)
        value_314 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_getState", 0.0, value_313, True)
        value_315 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_307, "_getState", value_314, True)
        value_316 = local_t2p_l108_d9cd7b3475_191
        value_317 = local_t2p_l105_94afa48e74_177
        value_318 = _Cell(value_317)
        def value_319(capture0):
            def invoke(argument1, argument2):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_320 = capture0._value if not capture0._state else capture0.get()
                value_321 = _Cell(value_320)
                return value_319(value_321)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac), (state, capture0,))
        value_322 = value_319(value_318)
        value_323 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_updateState", 1.0, value_322, True)
        value_324 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_316, "_updateState", value_323, True)
        value_325 = local_t2p_l108_d9cd7b3475_191
        value_326 = local_t2p_l105_94afa48e74_177
        value_327 = _Cell(value_326)
        def value_328(capture0):
            def invoke(argument1, argument2):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_329 = capture0._value if not capture0._state else capture0.get()
                value_330 = _Cell(value_329)
                return value_328(value_330)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b), (state, capture0,))
        value_331 = value_328(value_327)
        value_332 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_checkImpl", 1.0, value_331, True)
        value_333 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_325, "_checkImpl", value_332, True)
        value_334 = local_t2p_l108_d9cd7b3475_191
        value_335 = local_t2p_l105_94afa48e74_177
        value_336 = _Cell(value_335)
        def value_337(capture0):
            def invoke(argument1, argument2):
                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_338 = capture0._value if not capture0._state else capture0.get()
                value_339 = _Cell(value_338)
                return value_337(value_339)
            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd), (state, capture0,))
        value_340 = value_337(value_336)
        value_341 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_refresh", 0.0, value_340, True)
        value_342 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_334, "_refresh", value_341, True)
        value_343 = local_t2p_l108_d9cd7b3475_191
        value_344 = local_t2p_l105_94afa48e74_177
        value_345 = _Cell(value_344)
        def value_346(capture0):
            def invoke(argument1, argument2):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_347 = capture0._value if not capture0._state else capture0.get()
                value_348 = _Cell(value_347)
                return value_346(value_348)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_2363_e5d8ac0be0), (state, capture0,))
        value_349 = value_346(value_345)
        value_350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_setEpoch", 1.0, value_349, True)
        value_351 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_343, "_setEpoch", value_350, True)
        value_352 = local_t2p_l108_d9cd7b3475_191
        value_353 = local_t2p_l105_94afa48e74_177
        value_354 = _Cell(value_353)
        def value_355(capture0):
            def invoke(argument1, argument2):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_356 = capture0._value if not capture0._state else capture0.get()
                value_357 = _Cell(value_356)
                return value_355(value_357)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0), (state, capture0,))
        value_358 = value_355(value_354)
        value_359 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_358, True)
        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_361 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_352, "rawConfig", value_359, value_360, False, True)
        value_362 = local_t2p_l108_d9cd7b3475_191
        value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_364 = local_t2p_l105_94afa48e74_177
        value_365 = _Cell(value_364)
        def value_366(capture0):
            def invoke(argument1, argument2):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_367 = capture0._value if not capture0._state else capture0.get()
                value_368 = _Cell(value_367)
                return value_366(value_368)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2442_0aefda52be), (state, capture0,))
        value_369 = value_366(value_365)
        value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_369, True)
        value_371 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_362, "rawConfig", value_363, value_370, False, True)
        value_372 = local_t2p_l108_d9cd7b3475_191
        value_373 = local_t2p_l105_94afa48e74_177
        value_374 = _Cell(value_373)
        def value_375(capture0):
            def invoke(argument1, argument2):
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_376 = capture0._value if not capture0._state else capture0.get()
                value_377 = _Cell(value_376)
                return value_375(value_377)
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2484_2ac2fa3f7b), (state, capture0,))
        value_378 = value_375(value_374)
        value_379 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_378, True)
        value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_381 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_372, "effectiveConfig", value_379, value_380, False, True)
        value_382 = local_t2p_l108_d9cd7b3475_191
        value_383 = local_t2p_l105_94afa48e74_177
        value_384 = _Cell(value_383)
        def value_385(capture0):
            def invoke(argument1, argument2):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_386 = capture0._value if not capture0._state else capture0.get()
                value_387 = _Cell(value_386)
                return value_385(value_387)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2542_bb744b668c), (state, capture0,))
        value_388 = value_385(value_384)
        value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "resolveConfig", 1.0, value_388, True)
        value_390 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_382, "resolveConfig", value_389, True)
        value_391 = local_t2p_l108_d9cd7b3475_191
        value_392 = local_t2p_l105_94afa48e74_177
        value_393 = _Cell(value_392)
        def value_394(capture0):
            def invoke(argument1, argument2):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_395 = capture0._value if not capture0._state else capture0.get()
                value_396 = _Cell(value_395)
                return value_394(value_396)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14), (state, capture0,))
        value_397 = value_394(value_393)
        value_398 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "_reload", 0.0, value_397, True)
        value_399 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_391, "_reload", value_398, True)
        value_400 = local_t2p_l108_d9cd7b3475_191
        value_401 = local_t2p_l105_94afa48e74_177
        value_402 = _Cell(value_401)
        def value_403(capture0):
            def invoke(argument1, argument2):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_404 = capture0._value if not capture0._state else capture0.get()
                value_405 = _Cell(value_404)
                return value_403(value_405)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397), (state, capture0,))
        value_406 = value_403(value_402)
        value_407 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "_unload", 0.0, value_406, True)
        value_408 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_400, "_unload", value_407, True)
        value_409 = local_t2p_l108_d9cd7b3475_191
        value_410 = local_t2p_l105_94afa48e74_177
        value_411 = _Cell(value_410)
        def value_412(capture0):
            def invoke(argument1, argument2):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_413 = capture0._value if not capture0._state else capture0.get()
                value_414 = _Cell(value_413)
                return value_412(value_414)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67), (state, capture0,))
        value_415 = value_412(value_411)
        value_416 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "await", 0.0, value_415, True)
        value_417 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_409, "await", value_416, True)
        value_418 = local_t2p_l108_d9cd7b3475_191
        value_419 = local_t2p_l105_94afa48e74_177
        value_420 = _Cell(value_419)
        def value_421(capture0):
            def invoke(argument1, argument2):
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_422 = capture0._value if not capture0._state else capture0.get()
                value_423 = _Cell(value_422)
                return value_421(value_423)
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_met_b729afb602), (state, capture0,))
        value_424 = value_421(value_420)
        value_425 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "restart", 0.0, value_424, True)
        value_426 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_418, "restart", value_425, True)
        value_427 = local_t2p_l108_d9cd7b3475_191
        value_428 = local_t2p_l105_94afa48e74_177
        value_429 = _Cell(value_428)
        def value_430(capture0):
            def invoke(argument1, argument2):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_431 = capture0._value if not capture0._state else capture0.get()
                value_432 = _Cell(value_431)
                return value_430(value_432)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2947_548578cace), (state, capture0,))
        value_433 = value_430(value_429)
        value_434 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "update", 1.0, value_433, True)
        value_435 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_427, "update", value_434, True)
        value_436 = local_t2p_l105_94afa48e74_177
        value_437 = local_t2p_l107_4e12ac27c8_188
        value_438 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_436, value_437, True)
        value_439 = local_t2p_l107_4e12ac27c8_188
        value_440 = value_439
        value_441 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_176, value_440, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95(state, local_t2p_l200_41909c15b8_0, local_t2p_l201_6cec617665_1, local_t2p_l202_29620d5fd4_2, local_t2p_l203_4e0e49947a_3, local_t2p_l204_5d2babe075_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95"
    if not _by_value:
        local_t2p_l200_41909c15b8_0 = local_t2p_l200_41909c15b8_0._value if not local_t2p_l200_41909c15b8_0._state else local_t2p_l200_41909c15b8_0.get()
        local_t2p_l204_5d2babe075_4 = local_t2p_l204_5d2babe075_4._value if not local_t2p_l204_5d2babe075_4._state else local_t2p_l204_5d2babe075_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5414___87fdaf1b95 = True
    try:
        value_6 = local_t2p_l200_41909c15b8_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "logger", True)
        local_t2p_l205_1523613f66_7 = value_7
        value_9 = local_t2p_l205_1523613f66_7
        value_10 = "error"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l206_5d7f623191_12 = value_12
        value_14 = local_t2p_l205_1523613f66_7
        value_15 = local_t2p_l206_5d7f623191_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l207_f203ca8f52_16 = value_16
        value_18 = local_t2p_l207_f203ca8f52_16
        value_19 = local_t2p_l205_1523613f66_7
        value_20 = local_t2p_l206_5d7f623191_12
        value_21 = local_t2p_l204_5d2babe075_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l208_22c452a454_23 = _Cell(value_23)
        value_25 = local_t2p_l208_22c452a454_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345(state, local_t2p_l214_0cab2ba1c0_0, local_t2p_l215_d22d0faa12_1, local_t2p_l216_8c17a7d239_2, local_t2p_l217_b4ca42f6f8_3, local_t2p_l218_d0778f7314_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345"
    if not _by_value:
        local_t2p_l214_0cab2ba1c0_0 = local_t2p_l214_0cab2ba1c0_0._value if not local_t2p_l214_0cab2ba1c0_0._state else local_t2p_l214_0cab2ba1c0_0.get()
        local_t2p_l218_d0778f7314_4 = local_t2p_l218_d0778f7314_4._value if not local_t2p_l218_d0778f7314_4._state else local_t2p_l218_d0778f7314_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_6198___59ad03a345 = True
    try:
        value_6 = local_t2p_l218_d0778f7314_4
        local_t2p_l219_02df5149c4_6 = value_6
        value_8 = local_t2p_l219_02df5149c4_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l219_02df5149c4_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l219_02df5149c4_6
            value_18 = local_t2p_l214_0cab2ba1c0_0
            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
            value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_17, value_19, True)
            value_15 = value_20
        value_21 = value_15
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        value_23 = not (value_22)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        value_27 = not (value_26)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a"
    if not _by_value:
        local_t2p_l289_4cb4af9464_1 = local_t2p_l289_4cb4af9464_1._value if not local_t2p_l289_4cb4af9464_1._state else local_t2p_l289_4cb4af9464_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", False, True)
        local_t2p_l290_3751000242_3 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "execution", False, True)
        local_t2p_l291_5809a249c8_5 = value_5
        value_7 = local_t2p_l290_3751000242_3
        value_8 = local_t2p_l289_4cb4af9464_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "ctx", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "fiber", True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_10, True)
        value_12 = local_t2p_l290_3751000242_3
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "isLive", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        value_16 = not (value_15)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "AbortSignal", True, True)
            local_t2p_l292_88a9b18506_20 = value_20
            value_22 = local_t2p_l292_88a9b18506_20
            value_23 = "abort"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
            local_t2p_l293_f687b2b006_25 = value_25
            value_27 = local_t2p_l292_88a9b18506_20
            value_28 = local_t2p_l293_f687b2b006_25
            value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
            local_t2p_l294_45012bf809_29 = value_29
            value_31 = local_t2p_l294_45012bf809_29
            value_32 = local_t2p_l292_88a9b18506_20
            value_33 = local_t2p_l293_f687b2b006_25
            value_34 = _Vector([], 0)
            local_t2p_l295_2000fa4f39_34 = _Cell(value_34)
            value_36 = local_t2p_l295_2000fa4f39_34
            value_37 = value_36
            value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_37, True)
            value_39 = value_38
            return value_39
        else:
            pass
        value_40 = local_t2p_l291_5809a249c8_5
        value_41 = local_t2p_l290_3751000242_3
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        local_t2p_l296_e9b6d1fa5b_42 = value_42
        value_44 = "_execution"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        local_t2p_l297_2848b409cc_45 = value_45
        value_47 = local_t2p_l296_e9b6d1fa5b_42
        value_48 = local_t2p_l297_2848b409cc_45
        value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_47, value_48, True)
        local_t2p_l298_485020c907_49 = value_49
        value_51 = local_t2p_l298_485020c907_49
        value_52 = value_51.tag
        value_53 = value_52 == 0
        value_54 = value_53
        if not value_53:
            value_55 = local_t2p_l298_485020c907_49
            value_56 = value_55.tag
            value_57 = value_56 == 1
            value_54 = value_57
        if value_54:
            value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l299_75376850f1_59 = value_59
            value_61 = local_t2p_l299_75376850f1_59
            value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_63 = _Vector([], 0)
            local_t2p_l300_5837fcac6d_63 = _Cell(value_63)
            value_65 = local_t2p_l300_5837fcac6d_63
            value_66 = value_65
            value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_62, value_66, True)
            value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_61, "tasks", value_67, True)
            value_69 = local_t2p_l299_75376850f1_59
            value_70 = value_69
            local_t2p_l301_ffbfeb1fe0_70 = value_70
            value_72 = local_t2p_l296_e9b6d1fa5b_42
            value_73 = local_t2p_l297_2848b409cc_45
            value_74 = local_t2p_l301_ffbfeb1fe0_70
            value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_72, value_73, value_74, True, True)
            value_76 = local_t2p_l301_ffbfeb1fe0_70
            value_77 = value_76
            value_58 = value_77
        else:
            value_78 = local_t2p_l298_485020c907_49
            value_58 = value_78
        value_79 = value_58
        value_80 = value_79
        value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_80, True)
        value_82 = local_t2p_l291_5809a249c8_5
        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
        local_t2p_l302_10e8864d93_83 = value_83
        value_85 = "controller"
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        local_t2p_l303_3e82642130_86 = value_86
        value_88 = local_t2p_l302_10e8864d93_83
        value_89 = local_t2p_l303_3e82642130_86
        value_90 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_88, value_89, True)
        local_t2p_l304_f7bf752b09_90 = value_90
        value_92 = local_t2p_l304_f7bf752b09_90
        value_93 = value_92.tag
        value_94 = value_93 == 0
        value_95 = value_94
        if not value_94:
            value_96 = local_t2p_l304_f7bf752b09_90
            value_97 = value_96.tag
            value_98 = value_97 == 1
            value_95 = value_98
        if value_95:
            value_100 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "AbortController", True, True)
            value_101 = _Vector([], 0)
            local_t2p_l305_b60955803d_101 = _Cell(value_101)
            value_103 = local_t2p_l305_b60955803d_101
            value_104 = value_103
            value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_100, value_104, True)
            local_t2p_l306_e215249c92_105 = value_105
            value_107 = local_t2p_l302_10e8864d93_83
            value_108 = local_t2p_l303_3e82642130_86
            value_109 = local_t2p_l306_e215249c92_105
            value_110 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_107, value_108, value_109, True, True)
            value_111 = local_t2p_l306_e215249c92_105
            value_112 = value_111
            value_99 = value_112
        else:
            value_113 = local_t2p_l304_f7bf752b09_90
            value_99 = value_113
        value_114 = value_99
        value_115 = value_114
        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, "signal", True)
        return value_116
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_117
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d(state, local_t2p_l945_8ae1cd3c16_0, local_t2p_l946_98d75d0a2a_1, local_t2p_l947_dfaeb78d22_2, local_t2p_l948_6a49b6293e_3, local_t2p_l949_8b2ab5495f_4, local_t2p_l950_7de07bd2bf_5, local_t2p_l951_11288e5c97_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d"
    if not _by_value:
        local_t2p_l946_98d75d0a2a_1 = local_t2p_l946_98d75d0a2a_1._value if not local_t2p_l946_98d75d0a2a_1._state else local_t2p_l946_98d75d0a2a_1.get()
        local_t2p_l947_dfaeb78d22_2 = local_t2p_l947_dfaeb78d22_2._value if not local_t2p_l947_dfaeb78d22_2._state else local_t2p_l947_dfaeb78d22_2.get()
        local_t2p_l948_6a49b6293e_3 = local_t2p_l948_6a49b6293e_3._value if not local_t2p_l948_6a49b6293e_3._state else local_t2p_l948_6a49b6293e_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d = True
    try:
        value_8 = local_t2p_l947_dfaeb78d22_2
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "epoch", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_16
        else:
            pass
        value_17 = local_t2p_l947_dfaeb78d22_2
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        local_t2p_l952_472874aa9d_18 = value_18
        value_20 = "epoch"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        local_t2p_l953_200146000a_21 = value_21
        value_23 = False
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        local_t2p_l954_f29885f9c6_24 = value_24
        value_26 = local_t2p_l952_472874aa9d_18
        value_27 = local_t2p_l953_200146000a_21
        value_28 = local_t2p_l954_f29885f9c6_24
        value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
        value_30 = local_t2p_l954_f29885f9c6_24
        value_31 = value_30
        value_32 = value_31
        value_33 = local_t2p_l948_6a49b6293e_3
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = local_t2p_l946_98d75d0a2a_1
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l955_ed4038ec66_39 = _Cell(value_39)
        value_41 = local_t2p_l955_ed4038ec66_39
        value_42 = value_41
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_35, value_42, "finalizeDisposal", True, True)
        return value_43
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df(state, local_t2p_l1557_d39b357e03_0, local_t2p_l1558_54aa10e485_1, local_t2p_l1559_4bd30f882e_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df"
    if not _by_value:
        local_t2p_l1557_d39b357e03_0 = local_t2p_l1557_d39b357e03_0._value if not local_t2p_l1557_d39b357e03_0._state else local_t2p_l1557_d39b357e03_0.get()
        local_t2p_l1558_54aa10e485_1 = local_t2p_l1558_54aa10e485_1._value if not local_t2p_l1558_54aa10e485_1._state else local_t2p_l1558_54aa10e485_1.get()
        local_t2p_l1559_4bd30f882e_2 = local_t2p_l1559_4bd30f882e_2._value if not local_t2p_l1559_4bd30f882e_2._state else local_t2p_l1559_4bd30f882e_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_78b30342df = True
    try:
        value_4 = local_t2p_l1559_4bd30f882e_2
        value_5 = local_t2p_l1559_4bd30f882e_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "reason_27713", value_6, True)
        value_8 = local_t2p_l1559_4bd30f882e_2
        value_9 = local_t2p_l1557_d39b357e03_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1558_54aa10e485_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_f156eaafa2), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688(state, local_t2p_l1566_95039040d1_0, local_t2p_l1567_78e24b75a8_1, local_t2p_l1568_1f96886123_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688"
    if not _by_value:
        local_t2p_l1568_1f96886123_2 = local_t2p_l1568_1f96886123_2._value if not local_t2p_l1568_1f96886123_2._state else local_t2p_l1568_1f96886123_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_470745c688 = True
    try:
        value_4 = local_t2p_l1568_1f96886123_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2(state, local_t2p_l1576_0335a5efcf_0, local_t2p_l1577_59efa7a20f_1, local_t2p_l1578_7ac6d9586f_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2"
    if not _by_value:
        local_t2p_l1576_0335a5efcf_0 = local_t2p_l1576_0335a5efcf_0._value if not local_t2p_l1576_0335a5efcf_0._state else local_t2p_l1576_0335a5efcf_0.get()
        local_t2p_l1577_59efa7a20f_1 = local_t2p_l1577_59efa7a20f_1._value if not local_t2p_l1577_59efa7a20f_1._state else local_t2p_l1577_59efa7a20f_1.get()
        local_t2p_l1578_7ac6d9586f_2 = local_t2p_l1578_7ac6d9586f_2._value if not local_t2p_l1578_7ac6d9586f_2._state else local_t2p_l1578_7ac6d9586f_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2, unit_4d89f1d7a209, unit_5bbac5f8a3a6, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2 = True
    try:
        value_4 = local_t2p_l1578_7ac6d9586f_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "info_27540", True)
        local_t2p_l1579_8206e46504_5 = value_5
        value_7 = "error"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l1580_1909955480_8 = value_8
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_11 = _Vector([], 0)
        local_t2p_l1581_2d87df055c_11 = _Cell(value_11)
        value_13 = local_t2p_l1581_2d87df055c_11
        value_14 = value_13
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_14, True)
        local_t2p_l1582_c8f5bd2fef_15 = value_15
        value_17 = local_t2p_l1579_8206e46504_5
        value_18 = local_t2p_l1580_1909955480_8
        value_19 = local_t2p_l1582_c8f5bd2fef_15
        value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_17, value_18, value_19, True, True)
        value_21 = local_t2p_l1582_c8f5bd2fef_15
        value_22 = value_21
        value_23 = value_22
        value_24 = local_t2p_l1578_7ac6d9586f_2
        value_25 = local_t2p_l1576_0335a5efcf_0
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l1577_59efa7a20f_1
        value_28 = _Cell(value_27)
        def value_29(capture0, capture1):
            def invoke(argument2):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                value_32 = capture1._value if not capture1._state else capture1.get()
                value_33 = _Cell(value_32)
                return value_29(value_31, value_33)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a), (state, capture0, capture1,))
        value_34 = value_29(value_26, value_28)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882(state, local_t2p_l1583_a645ce4491_0, local_t2p_l1584_dc044e874b_1, local_t2p_l1585_321631bf4c_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882"
    if not _by_value:
        local_t2p_l1583_a645ce4491_0 = local_t2p_l1583_a645ce4491_0._value if not local_t2p_l1583_a645ce4491_0._state else local_t2p_l1583_a645ce4491_0.get()
        local_t2p_l1584_dc044e874b_1 = local_t2p_l1584_dc044e874b_1._value if not local_t2p_l1584_dc044e874b_1._state else local_t2p_l1584_dc044e874b_1.get()
        local_t2p_l1585_321631bf4c_2 = local_t2p_l1585_321631bf4c_2._value if not local_t2p_l1585_321631bf4c_2._state else local_t2p_l1585_321631bf4c_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882 = True
    try:
        value_4 = local_t2p_l1585_321631bf4c_2
        value_5 = local_t2p_l1585_321631bf4c_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = local_t2p_l1583_a645ce4491_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1584_dc044e874b_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _Cell(value_14)
                return value_11(value_13, value_15)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_275_1e60dbfab2), (state, capture0, capture1,))
        value_16 = value_11(value_8, value_10)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_6, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70(state, local_t2p_l1608_e83a8139ff_0, local_t2p_l1609_1393d963e2_1, local_t2p_l1610_c5bb484954_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70"
    if not _by_value:
        local_t2p_l1608_e83a8139ff_0 = local_t2p_l1608_e83a8139ff_0._value if not local_t2p_l1608_e83a8139ff_0._state else local_t2p_l1608_e83a8139ff_0.get()
        local_t2p_l1609_1393d963e2_1 = local_t2p_l1609_1393d963e2_1._value if not local_t2p_l1609_1393d963e2_1._state else local_t2p_l1609_1393d963e2_1.get()
        local_t2p_l1610_c5bb484954_2 = local_t2p_l1610_c5bb484954_2._value if not local_t2p_l1610_c5bb484954_2._state else local_t2p_l1610_c5bb484954_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70, unit_5b13a77dc822, unit_5bbac5f8a3a6, unit_5f1acd6a945c, unit_7d0fb497d195, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70 = True
    try:
        value_4 = local_t2p_l1610_c5bb484954_2
        value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, "composeError", "composeError", True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l1610_c5bb484954_2
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_8, "dispose_27480", True)
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1609_1393d963e2_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 1.0, value_18, True)
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1610_c5bb484954_2
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_21, True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "_runner", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "getOuterStack", True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_20, value_25], 2)
        local_t2p_l1611_a7bad2e2da_26 = _Cell(value_26)
        value_28 = local_t2p_l1611_a7bad2e2da_26
        value_29 = value_28
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_29, "composeError", True, True)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_30, True)
        value_32 = local_t2p_l1610_c5bb484954_2
        value_33 = local_t2p_l1608_e83a8139ff_0
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l1609_1393d963e2_1
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1):
            def invoke(argument2):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _Cell(value_41)
                return value_37(value_40, value_42)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc), (state, capture0, capture1,))
        value_43 = value_37(value_34, value_36)
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_43, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988(state, local_t2p_l1615_5019fb7d16_0, local_t2p_l1616_53e1bde191_1, local_t2p_l1617_f1611a09e7_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988"
    if not _by_value:
        local_t2p_l1615_5019fb7d16_0 = local_t2p_l1615_5019fb7d16_0._value if not local_t2p_l1615_5019fb7d16_0._state else local_t2p_l1615_5019fb7d16_0.get()
        local_t2p_l1616_53e1bde191_1 = local_t2p_l1616_53e1bde191_1._value if not local_t2p_l1616_53e1bde191_1._state else local_t2p_l1616_53e1bde191_1.get()
        local_t2p_l1617_f1611a09e7_2 = local_t2p_l1617_f1611a09e7_2._value if not local_t2p_l1617_f1611a09e7_2._state else local_t2p_l1617_f1611a09e7_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988, unit_a0a667bbea49, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_924f33c988 = True
    try:
        value_4 = local_t2p_l1617_f1611a09e7_2
        value_5 = local_t2p_l1615_5019fb7d16_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1616_53e1bde191_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_9(value_12, value_14)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_274_a1e71d68ff), (state, capture0, capture1,))
        value_15 = value_9(value_6, value_8)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_4, value_15, True)
        value_17 = local_t2p_l1617_f1611a09e7_2
        value_18 = local_t2p_l1615_5019fb7d16_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1616_53e1bde191_1
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1):
            def invoke(argument2):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                return value_22(value_25, value_27)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200), (state, capture0, capture1,))
        value_28 = value_22(value_19, value_21)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c(state, local_t2p_l1659_bbf23fe095_0, local_t2p_l1660_fd26f1426b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c"
    if not _by_value:
        local_t2p_l1659_bbf23fe095_0 = local_t2p_l1659_bbf23fe095_0._value if not local_t2p_l1659_bbf23fe095_0._state else local_t2p_l1659_bbf23fe095_0.get()
        local_t2p_l1660_fd26f1426b_1 = local_t2p_l1660_fd26f1426b_1._value if not local_t2p_l1660_fd26f1426b_1._state else local_t2p_l1660_fd26f1426b_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ce1b27041777, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_5b64f51a6c = True
    try:
        value_3 = local_t2p_l1660_fd26f1426b_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l1661_52dbb4c987_4 = value_4
        value_6 = "_release"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1662_2eeae88397_7 = value_7
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l1663_6fcafa651f_9 = value_9
        value_11 = local_t2p_l1661_52dbb4c987_4
        value_12 = local_t2p_l1662_2eeae88397_7
        value_13 = local_t2p_l1663_6fcafa651f_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l1663_6fcafa651f_9
        value_16 = value_15
        value_17 = value_16
        value_18 = local_t2p_l1660_fd26f1426b_1
        value_19 = local_t2p_l1659_bbf23fe095_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a(state, capture0, _Cell(argument1))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6b103e952a), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f(state, local_t2p_l1722_6f7e1af8a8_0, local_t2p_l1723_8c3b309948_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f"
    if not _by_value:
        local_t2p_l1722_6f7e1af8a8_0 = local_t2p_l1722_6f7e1af8a8_0._value if not local_t2p_l1722_6f7e1af8a8_0._state else local_t2p_l1722_6f7e1af8a8_0.get()
        local_t2p_l1723_8c3b309948_1 = local_t2p_l1723_8c3b309948_1._value if not local_t2p_l1723_8c3b309948_1._state else local_t2p_l1723_8c3b309948_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f, unit_60fbd6d9aa40, unit_7d0fb497d195, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a03bc5f66f = True
    try:
        value_3 = local_t2p_l1723_8c3b309948_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1723_8c3b309948_1
            value_7 = local_t2p_l1722_6f7e1af8a8_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1723_8c3b309948_1
            value_15 = local_t2p_l1722_6f7e1af8a8_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34(state, local_t2p_l1849_0bfb7e6490_0, local_t2p_l1850_2aec6ece6e_1, local_t2p_l1851_a3abf82a2e_2, local_t2p_l1852_16a853ecf2_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34 = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005 = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005, unit_11ed6c08da3e, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_fiber_ts:2770", "resolveConfig", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
