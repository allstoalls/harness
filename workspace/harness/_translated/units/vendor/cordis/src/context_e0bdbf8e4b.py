# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9 = False
def fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9(state) -> None:
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9 = True
    try:
        value_1 = state.global_vendor_cordis_src_context_ts_Context_224_4026dc848b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Context", False, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l1_135d58562b_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l2_2f5406a576_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Context", value_11, value_12, True)
        local_t2p_l3_4724bf89c3_13 = value_13
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = local_t2p_l3_4724bf89c3_13
        value_19 = local_t2p_l1_135d58562b_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "is", 1.0, value_24, True)
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_18, "is", value_25, True)
        value_27 = local_t2p_l4_683efe3e44_16
        value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l5_b0cb50bf84_28 = value_28
        value_30 = local_t2p_l5_b0cb50bf84_28
        value_31 = "for"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l6_67104717c4_33 = value_33
        value_35 = local_t2p_l5_b0cb50bf84_28
        value_36 = local_t2p_l6_67104717c4_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l7_cf2c831fd4_37 = value_37
        value_39 = local_t2p_l7_cf2c831fd4_37
        value_40 = local_t2p_l5_b0cb50bf84_28
        value_41 = local_t2p_l6_67104717c4_33
        value_42 = "nodejs.util.inspect.custom"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l8_73d7c64049_45 = _Cell(value_45)
        value_47 = local_t2p_l8_73d7c64049_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_48, True)
        value_50 = value_49
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_50, True)
        value_52 = local_t2p_l1_135d58562b_2
        value_53 = _Cell(value_52)
        def value_54(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_55 = capture0._value if not capture0._state else capture0.get()
                value_56 = _Cell(value_55)
                return value_54(value_56)
            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2), (state, capture0,))
        value_57 = value_54(value_53)
        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 0.0, value_57, True)
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_27, value_51, value_58, "method", True)
        value_60 = local_t2p_l4_683efe3e44_16
        value_61 = local_t2p_l1_135d58562b_2
        value_62 = _Cell(value_61)
        def value_63(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_64 = capture0._value if not capture0._state else capture0.get()
                value_65 = _Cell(value_64)
                return value_63(value_65)
            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d), (state, capture0,))
        value_66 = value_63(value_62)
        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "extend", 0.0, value_66, True)
        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_60, "extend", value_67, True)
        value_69 = local_t2p_l4_683efe3e44_16
        value_70 = local_t2p_l1_135d58562b_2
        value_71 = _Cell(value_70)
        def value_72(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_73 = capture0._value if not capture0._state else capture0.get()
                value_74 = _Cell(value_73)
                return value_72(value_74)
            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60), (state, capture0,))
        value_75 = value_72(value_71)
        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "isolate", 2.0, value_75, True)
        value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_69, "isolate", value_76, True)
        value_78 = local_t2p_l4_683efe3e44_16
        value_79 = local_t2p_l1_135d58562b_2
        value_80 = _Cell(value_79)
        def value_81(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_82 = capture0._value if not capture0._state else capture0.get()
                value_83 = _Cell(value_82)
                return value_81(value_83)
            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c), (state, capture0,))
        value_84 = value_81(value_80)
        value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "intercept", 2.0, value_84, True)
        value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_78, "intercept", value_85, True)
        value_87 = local_t2p_l1_135d58562b_2
        value_88 = local_t2p_l3_4724bf89c3_13
        value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_88, True)
        value_90 = local_t2p_l3_4724bf89c3_13
        local_t2p_l9_48b1474cb7_90 = value_90
        value_92 = local_t2p_l3_4724bf89c3_13
        value_93 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_93 = value_93._value if not value_93._state else value_93.get()
        value_94 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_93, "symbols", "symbols", True)
        value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_94, "root", True)
        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_92, "root", value_95, True)
        value_97 = local_t2p_l3_4724bf89c3_13
        local_t2p_l10_bfb1783f2d_97 = value_97
        value_99 = local_t2p_l3_4724bf89c3_13
        value_100 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_100 = value_100._value if not value_100._state else value_100.get()
        value_101 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_100, "symbols", "symbols", True)
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "effect", True)
        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_99, "effect", value_102, True)
        value_104 = local_t2p_l3_4724bf89c3_13
        local_t2p_l11_3de17e38ad_104 = value_104
        value_106 = local_t2p_l3_4724bf89c3_13
        value_107 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_107 = value_107._value if not value_107._state else value_107.get()
        value_108 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_107, "symbols", "symbols", True)
        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "filter", True)
        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_106, "filter", value_109, True)
        value_111 = local_t2p_l3_4724bf89c3_13
        local_t2p_l12_ce5cecb714_111 = value_111
        value_113 = local_t2p_l3_4724bf89c3_13
        value_114 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_114 = value_114._value if not value_114._state else value_114.get()
        value_115 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_114, "symbols", "symbols", True)
        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, "isolate", True)
        value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_113, "isolate", value_116, True)
        value_118 = local_t2p_l3_4724bf89c3_13
        local_t2p_l13_7c5e0b83ce_118 = value_118
        value_120 = local_t2p_l3_4724bf89c3_13
        value_121 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_121 = value_121._value if not value_121._state else value_121.get()
        value_122 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_121, "symbols", "symbols", True)
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_122, "intercept", True)
        value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_120, "intercept", value_123, True)
        value_125 = local_t2p_l3_4724bf89c3_13
        local_t2p_l14_1e0578a88a_125 = value_125
        value_127 = local_t2p_l1_135d58562b_2
        value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_127, "Context", True)
        value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_128, "is", True)
        local_t2p_l15_c11a0aeb31_129 = value_129
        value_131 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, "toPrimitive", True)
        local_t2p_l16_0ee134e0ea_132 = value_132
        value_134 = local_t2p_l1_135d58562b_2
        value_135 = _Cell(value_134)
        def value_136(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_137 = capture0._value if not capture0._state else capture0.get()
                value_138 = _Cell(value_137)
                return value_136(value_138)
            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e), (state, capture0,))
        value_139 = value_136(value_135)
        value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_139, True)
        local_t2p_l17_abcbcd630c_140 = value_140
        value_142 = local_t2p_l15_c11a0aeb31_129
        value_143 = local_t2p_l16_0ee134e0ea_132
        value_144 = local_t2p_l17_abcbcd630c_140
        value_145 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_142, value_143, value_144, True, True)
        value_146 = local_t2p_l17_abcbcd630c_140
        value_147 = value_146
        value_148 = value_147
        value_149 = local_t2p_l1_135d58562b_2
        value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_149, "Context", True)
        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "prototype", True)
        local_t2p_l18_8601e4b9fd_151 = value_151
        value_153 = local_t2p_l1_135d58562b_2
        value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_153, "Context", True)
        value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_154, "is", True)
        local_t2p_l19_4c1a73dcb3_155 = value_155
        value_157 = True
        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
        local_t2p_l20_414de710bd_158 = value_158
        value_160 = local_t2p_l18_8601e4b9fd_151
        value_161 = local_t2p_l19_4c1a73dcb3_155
        value_162 = local_t2p_l20_414de710bd_158
        value_163 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_160, value_161, value_162, True, True)
        value_164 = local_t2p_l20_414de710bd_158
        value_165 = value_164
        value_166 = value_165
        value_167 = local_t2p_l3_4724bf89c3_13
        value_168 = value_167
        value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_168, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50 = False
def fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50, unit_14789ed3641d, unit_276400ce220d, unit_2e5ff991553d, unit_5b13a77dc822, unit_adc6ddd27694, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50:
        from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50 = True
    try:
        value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12], 6)
        local_t2p_l21_5df930dc86_13 = _Cell(value_13)
        value_15 = local_t2p_l21_5df930dc86_13
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0 = False
def fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0(state) -> None:
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__ea5aaafbe0 = True
    try:
        value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617 = False
def fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617 = True
    try:
        value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Context", value_1, "Context_2241", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l22_ac72df1520_6 = _Cell(value_6)
        value_8 = local_t2p_l22_ac72df1520_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9 = False
def fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9 = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "EventsService", "./events.ts", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961(state)
            def clone():
                return value_5()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "LoggerService", "./logger.ts", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9(state)
            def clone():
                return value_9()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ReflectService", "./reflect.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513(state)
            def clone():
                return value_13()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "RegistryService", "./registry.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "getTraceable", "./utils.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d(state)
            def clone():
                return value_21()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "normalizeServiceName", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d(state)
            def clone():
                return value_25()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "symbols", "./utils.ts", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__b521387872(state)
            def clone():
                return value_29()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__b521387872, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__b521387872), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Fiber", "./fiber.ts", value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32], 8)
        local_t2p_l23_70c7383ef8_33 = _Cell(value_33)
        value_35 = local_t2p_l23_70c7383ef8_33
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620 = False
def fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620, unit_2e5ff991553d
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__1c78d24620 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961 = False
def fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__34ce4f8961 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9 = False
def fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9:
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__554ab7abf9 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513 = False
def fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513, unit_14789ed3641d
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513:
        from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__0307ad5513 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d = False
def fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__f0b425726d = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_context_ts_t2p_module__b521387872 = False
def fn_vendor_cordis_src_context_ts_t2p_module__b521387872(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__b521387872"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__b521387872, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__b521387872:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__b521387872 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a = False
def fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a = True
    try:
        value_4 = local_t2p_l26_3953cfda15_2
        local_t2p_l27_bbe1d21ecf_4 = value_4
        value_6 = local_t2p_l27_bbe1d21ecf_4
        value_7 = value_6.tag
        value_8 = value_7 == 0
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l27_bbe1d21ecf_4
            value_11 = value_10.tag
            value_12 = value_11 == 1
            value_9 = value_12
        if value_9:
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_13 = value_14
        else:
            value_15 = local_t2p_l27_bbe1d21ecf_4
            value_16 = local_t2p_l24_80c640f929_0
            value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, "Context", True)
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "is", True)
            value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_15, value_18, True)
            value_13 = value_19
        value_20 = value_13
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        value_22 = not (value_21)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        value_26 = not (value_25)
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
        return value_28
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092 = False
def fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_context_ts_t2p_call_34_c6db505092 = True
    try:
        value_4 = local_t2p_l28_fa5f01525c_0
        value_5 = local_t2p_l29_4c5d1997b2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l30_f4b3324412_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_cordis_src_context_ts_t2p_method__8679fdb24a(state, value_4, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808 = False
def fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l35_b2aa569bbd_5 = value_5
        value_7 = local_t2p_l35_b2aa569bbd_5
        value_8 = "for"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l36_817f2a98e4_10 = value_10
        value_12 = local_t2p_l35_b2aa569bbd_5
        value_13 = local_t2p_l36_817f2a98e4_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l37_91a9f6584d_14 = value_14
        value_16 = local_t2p_l37_91a9f6584d_14
        value_17 = local_t2p_l35_b2aa569bbd_5
        value_18 = local_t2p_l36_817f2a98e4_10
        value_19 = "cordis.is"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l38_1ba6fabe56_22 = _Cell(value_22)
        value_24 = local_t2p_l38_1ba6fabe56_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        return value_27
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_35_ffafd9c41e"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
        local_t2p_l43_afdf41e8b9_4 = local_t2p_l43_afdf41e8b9_4._value if not local_t2p_l43_afdf41e8b9_4._state else local_t2p_l43_afdf41e8b9_4.get()
    try:
        value_6 = local_t2p_l39_f5e4bdac94_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l43_afdf41e8b9_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l40_8779ef86a9_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l41_2e65edf862_2
        value_13 = _Cell(value_12)
        value_14 = fn_vendor_cordis_src_context_ts_t2p_fn_3558_b731e6c808(state, value_7, value_9, value_11, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf = False
def fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf"
    if not _by_value:
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf = True
    try:
        value_3 = "Context <"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = local_t2p_l45_43479e4ff3_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "fiber", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "name", True)
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_7, True)
        value_9 = ">"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_8, value_10, True)
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_4, value_11, True)
        return value_12
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_42_880f9b42e2"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
    try:
        value_4 = local_t2p_l46_1d7e83e9bb_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l47_e24738c294_1
        value_7 = fn_vendor_cordis_src_context_ts_t2p_method__8f3b2247cf(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440 = False
def fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440"
    if not _by_value:
        local_t2p_l50_a93244f920_1 = local_t2p_l50_a93244f920_1._value if not local_t2p_l50_a93244f920_1._state else local_t2p_l50_a93244f920_1.get()
        local_t2p_l51_495981ac44_2 = local_t2p_l51_495981ac44_2._value if not local_t2p_l51_495981ac44_2._state else local_t2p_l51_495981ac44_2.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440 = True
    try:
        value_4 = local_t2p_l51_495981ac44_2
        local_t2p_l52_4223434bf1_4 = value_4
        value_6 = local_t2p_l52_4223434bf1_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = _storage._equal_e18b50ad06c684(value_6, value_7)
        if value_8:
            value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l53_5fc9cb59f5_10 = value_10
            value_12 = local_t2p_l53_5fc9cb59f5_10
            value_13 = value_12
            value_9 = value_13
        else:
            value_14 = local_t2p_l52_4223434bf1_4
            value_9 = value_14
        value_15 = value_9
        local_t2p_l54_0591951947_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "shadow", False, True)
        local_t2p_l55_88de113ff7_17 = value_17
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
        local_t2p_l56_3eec12e389_19 = value_19
        value_21 = local_t2p_l55_88de113ff7_17
        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l57_b6d032597d_22 = value_22
        value_24 = local_t2p_l57_b6d032597d_22
        value_25 = "getOwnPropertyDescriptor"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
        local_t2p_l58_6c79e4146d_27 = value_27
        value_29 = local_t2p_l57_b6d032597d_22
        value_30 = local_t2p_l58_6c79e4146d_27
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
        local_t2p_l59_1390630493_31 = value_31
        value_33 = local_t2p_l59_1390630493_31
        value_34 = local_t2p_l57_b6d032597d_22
        value_35 = local_t2p_l58_6c79e4146d_27
        value_36 = local_t2p_l50_a93244f920_1
        value_37 = _Cell(value_36)
        value_38 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, "symbols", "symbols", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "shadow", True)
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_37, value_41], 2)
        local_t2p_l60_9f8a8b22eb_42 = _Cell(value_42)
        value_44 = local_t2p_l60_9f8a8b22eb_42
        value_45 = value_44
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_45, True)
        value_47 = value_46
        local_t2p_l61_2f58a2b6a6_47 = value_47
        value_49 = local_t2p_l61_2f58a2b6a6_47
        value_50 = value_49.tag
        value_51 = value_50 == 0
        value_52 = value_51
        if not value_51:
            value_53 = local_t2p_l61_2f58a2b6a6_47
            value_54 = value_53.tag
            value_55 = value_54 == 1
            value_52 = value_55
        if value_52:
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_56 = value_57
        else:
            value_58 = local_t2p_l61_2f58a2b6a6_47
            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "value", True)
            value_56 = value_59
        value_60 = value_56
        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_60, True)
        value_62 = local_t2p_l56_3eec12e389_19
        value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l62_b3013a9588_63 = value_63
        value_65 = local_t2p_l62_b3013a9588_63
        value_66 = "create"
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
        local_t2p_l63_db453540ac_68 = value_68
        value_70 = local_t2p_l62_b3013a9588_63
        value_71 = local_t2p_l63_db453540ac_68
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
        local_t2p_l64_adcd6ff785_72 = value_72
        value_74 = local_t2p_l64_adcd6ff785_72
        value_75 = local_t2p_l62_b3013a9588_63
        value_76 = local_t2p_l63_db453540ac_68
        value_77 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_77 = value_77._value if not value_77._state else value_77.get()
        value_78 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_77, "getTraceable", "getTraceable", True)
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_80 = local_t2p_l50_a93244f920_1
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l50_a93244f920_1
        value_83 = _Cell(value_82)
        value_84 = _Vector([value_81, value_83], 2)
        local_t2p_l65_f9c133897b_84 = _Cell(value_84)
        value_86 = local_t2p_l65_f9c133897b_84
        value_87 = value_86
        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_78, value_79, value_87, "getTraceable", True, True)
        value_89 = _Cell(value_88)
        value_90 = _Vector([value_89], 1)
        local_t2p_l66_5e235f308e_90 = _Cell(value_90)
        value_92 = local_t2p_l66_5e235f308e_90
        value_93 = value_92
        value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_93, True)
        value_95 = value_94
        value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_95, True)
        value_97 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l67_c324e1f797_97 = value_97
        value_99 = local_t2p_l67_c324e1f797_97
        value_100 = "ownKeys"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_99, value_101, True)
        local_t2p_l68_7c1e8a52bd_102 = value_102
        value_104 = local_t2p_l67_c324e1f797_97
        value_105 = local_t2p_l68_7c1e8a52bd_102
        value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_104, value_105, True)
        local_t2p_l69_b7c6e616fa_106 = value_106
        value_108 = local_t2p_l69_b7c6e616fa_106
        value_109 = local_t2p_l67_c324e1f797_97
        value_110 = local_t2p_l68_7c1e8a52bd_102
        value_111 = local_t2p_l54_0591951947_15
        value_112 = _Cell(value_111)
        value_113 = _Vector([value_112], 1)
        local_t2p_l70_df915044d4_113 = _Cell(value_113)
        value_115 = local_t2p_l70_df915044d4_113
        value_116 = value_115
        value_117 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_108, value_109, value_110, value_116, True)
        value_118 = value_117
        value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_118, True)
        local_t2p_l71_410ee583b3_119 = value_119
        value_121 = local_t2p_l71_410ee583b3_119
        value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_121, 0.0, True)
        local_t2p_l72_8a8b358134_122 = value_122
        value_124 = None
        try:
            try:
                while True:
                    value_126 = local_t2p_l72_8a8b358134_122
                    value_127 = value_126 >= 0.0
                    value_128 = value_127
                    if not value_128:
                        break
                    try:
                        def value_129():
                            nonlocal local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l72_8a8b358134_122
                            value_130 = local_t2p_l71_410ee583b3_119
                            value_131 = local_t2p_l72_8a8b358134_122
                            value_132 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_130, value_131, True)
                            local_t2p_l73_0c46b7f83c_132 = value_132
                            value_134 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l74_dfd2936577_134 = value_134
                            value_136 = local_t2p_l74_dfd2936577_134
                            value_137 = "defineProperty"
                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                            value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_136, value_138, True)
                            local_t2p_l75_8904cfc5f1_139 = value_139
                            value_141 = local_t2p_l74_dfd2936577_134
                            value_142 = local_t2p_l75_8904cfc5f1_139
                            value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_141, value_142, True)
                            local_t2p_l76_7abea40ec6_143 = value_143
                            value_145 = local_t2p_l76_7abea40ec6_143
                            value_146 = local_t2p_l74_dfd2936577_134
                            value_147 = local_t2p_l75_8904cfc5f1_139
                            value_148 = local_t2p_l56_3eec12e389_19
                            value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148, True)
                            value_150 = _Cell(value_149)
                            value_151 = local_t2p_l73_0c46b7f83c_132
                            value_152 = _Cell(value_151)
                            value_153 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l77_93acd82ba8_153 = value_153
                            value_155 = local_t2p_l77_93acd82ba8_153
                            value_156 = "getOwnPropertyDescriptor"
                            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                            value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_155, value_157, True)
                            local_t2p_l78_74f2c69a00_158 = value_158
                            value_160 = local_t2p_l77_93acd82ba8_153
                            value_161 = local_t2p_l78_74f2c69a00_158
                            value_162 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_160, value_161, True)
                            local_t2p_l79_e582939d8a_162 = value_162
                            value_164 = local_t2p_l79_e582939d8a_162
                            value_165 = local_t2p_l77_93acd82ba8_153
                            value_166 = local_t2p_l78_74f2c69a00_158
                            value_167 = local_t2p_l54_0591951947_15
                            value_168 = _Cell(value_167)
                            value_169 = local_t2p_l73_0c46b7f83c_132
                            value_170 = _Cell(value_169)
                            value_171 = _Vector([value_168, value_170], 2)
                            local_t2p_l80_57d75c6e32_171 = _Cell(value_171)
                            value_173 = local_t2p_l80_57d75c6e32_171
                            value_174 = value_173
                            value_175 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_164, value_165, value_166, value_174, True)
                            value_176 = value_175
                            value_177 = _Cell(value_176)
                            value_178 = _Vector([value_150, value_152, value_177], 3)
                            local_t2p_l81_ac80d6242e_178 = _Cell(value_178)
                            value_180 = local_t2p_l81_ac80d6242e_178
                            value_181 = value_180
                            value_182 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_145, value_146, value_147, value_181, True)
                            value_183 = value_182
                        value_129()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_184():
                            nonlocal local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l72_8a8b358134_122
                            value_185 = local_t2p_l71_410ee583b3_119
                            value_186 = local_t2p_l72_8a8b358134_122
                            value_187 = value_186 + 1.0
                            value_188 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_185, value_187, True)
                            local_t2p_l72_8a8b358134_122 = value_188
                        value_184()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_125:
                if value_125.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l82_620cd159b2_188 = _Cell(value_125.value)
                    value_190 = None
                    try:
                        try:
                            def value_192():
                                nonlocal local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l72_8a8b358134_122
                                value_193 = local_t2p_l71_410ee583b3_119
                                value_194 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_193, True)
                            value_192()
                        except _Thrown as value_191:
                            if value_191.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l83_8862fa430a_194 = _Cell(value_191.value)
                            else:
                                raise
                    except BaseException as value_191:
                        value_190 = value_191
                    if not isinstance(value_190, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_190):
                                pass
                        except BaseException as value_191:
                            value_190 = value_191
                    if value_190 is not None:
                        raise value_190
                    value_196 = local_t2p_l82_620cd159b2_188._value if not local_t2p_l82_620cd159b2_188._state else local_t2p_l82_620cd159b2_188.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_196, True)
                else:
                    raise
        except BaseException as value_125:
            value_124 = value_125
        if not isinstance(value_124, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_124):
                    value_197 = local_t2p_l71_410ee583b3_119
                    value_198 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_197, True)
            except BaseException as value_125:
                value_124 = value_125
        if value_124 is not None:
            raise value_124
        value_199 = local_t2p_l55_88de113ff7_17
        value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199, True)
        value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_200, True)
        value_202 = not (value_201)
        value_203 = value_202
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
        value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_204, True)
        if value_205:
            value_206 = local_t2p_l56_3eec12e389_19
            value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206, True)
            raise _Return(value_207)
        else:
            pass
        value_208 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l84_b80febd6a6_208 = value_208
        value_210 = local_t2p_l84_b80febd6a6_208
        value_211 = "assign"
        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
        value_213 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_210, value_212, True)
        local_t2p_l85_d19e62c43f_213 = value_213
        value_215 = local_t2p_l84_b80febd6a6_208
        value_216 = local_t2p_l85_d19e62c43f_213
        value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_215, value_216, True)
        local_t2p_l86_e42fdd540d_217 = value_217
        value_219 = local_t2p_l86_e42fdd540d_217
        value_220 = local_t2p_l84_b80febd6a6_208
        value_221 = local_t2p_l85_d19e62c43f_213
        value_222 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l87_b8501ed3b0_222 = value_222
        value_224 = local_t2p_l87_b8501ed3b0_222
        value_225 = "create"
        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
        value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_224, value_226, True)
        local_t2p_l88_53a4f681e3_227 = value_227
        value_229 = local_t2p_l87_b8501ed3b0_222
        value_230 = local_t2p_l88_53a4f681e3_227
        value_231 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_229, value_230, True)
        local_t2p_l89_8ab40717a2_231 = value_231
        value_233 = local_t2p_l89_8ab40717a2_231
        value_234 = local_t2p_l87_b8501ed3b0_222
        value_235 = local_t2p_l88_53a4f681e3_227
        value_236 = local_t2p_l56_3eec12e389_19
        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
        value_238 = _Cell(value_237)
        value_239 = _Vector([value_238], 1)
        local_t2p_l90_7eadb0def4_239 = _Cell(value_239)
        value_241 = local_t2p_l90_7eadb0def4_239
        value_242 = value_241
        value_243 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_233, value_234, value_235, value_242, True)
        value_244 = value_243
        value_245 = _Cell(value_244)
        value_246 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l91_73f9084c56_246 = value_246
        value_248 = local_t2p_l91_73f9084c56_246
        value_249 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_249 = value_249._value if not value_249._state else value_249.get()
        value_250 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_249, "symbols", "symbols", True)
        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_250, "shadow", True)
        value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_251, True)
        value_253 = local_t2p_l55_88de113ff7_17
        value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
        value_255 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_248, value_252, value_254, True)
        value_256 = local_t2p_l91_73f9084c56_246
        value_257 = value_256
        value_258 = _Cell(value_257)
        value_259 = _Vector([value_245, value_258], 2)
        local_t2p_l92_887e886a3b_259 = _Cell(value_259)
        value_261 = local_t2p_l92_887e886a3b_259
        value_262 = value_261
        value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_219, value_220, value_221, value_262, True)
        value_264 = value_263
        raise _Return(value_264)
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_265)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d = False
def fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
        local_t2p_l94_457d2acd90_1 = local_t2p_l94_457d2acd90_1._value if not local_t2p_l94_457d2acd90_1._state else local_t2p_l94_457d2acd90_1.get()
        local_t2p_l95_83189293b8_2 = local_t2p_l95_83189293b8_2._value if not local_t2p_l95_83189293b8_2._state else local_t2p_l95_83189293b8_2.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_context_ts_t2p_call_47_c9cf59503d = True
    try:
        value_4 = local_t2p_l93_bae8f70828_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l94_457d2acd90_1
        value_7 = local_t2p_l95_83189293b8_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_cordis_src_context_ts_t2p_method__3cab7d2440(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1 = False
def fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2, local_t2p_l99_92f082e013_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1"
    if not _by_value:
        local_t2p_l97_710aa6b62f_1 = local_t2p_l97_710aa6b62f_1._value if not local_t2p_l97_710aa6b62f_1._state else local_t2p_l97_710aa6b62f_1.get()
        local_t2p_l99_92f082e013_3 = local_t2p_l99_92f082e013_3._value if not local_t2p_l99_92f082e013_3._state else local_t2p_l99_92f082e013_3.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "shadow", False, True)
        local_t2p_l100_b145b592de_5 = value_5
        value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, "normalizeServiceName", "normalizeServiceName", True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l98_fb80d8a83a_2._value if not local_t2p_l98_fb80d8a83a_2._state else local_t2p_l98_fb80d8a83a_2.get()
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l101_11840e347f_12 = _Cell(value_12)
        value_14 = local_t2p_l101_11840e347f_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "normalizeServiceName", True, True)
        local_t2p_l102_cfdbf1cea5_16 = value_16
        value_18 = local_t2p_l102_cfdbf1cea5_16
        local_t2p_l98_fb80d8a83a_2._value = value_18
        local_t2p_l98_fb80d8a83a_2._state = 0
        value_19 = local_t2p_l102_cfdbf1cea5_16
        value_20 = value_19
        value_21 = value_20
        value_22 = local_t2p_l100_b145b592de_5
        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l103_c6600a5705_23 = value_23
        value_25 = local_t2p_l103_c6600a5705_23
        value_26 = "create"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l104_7e36effbcb_28 = value_28
        value_30 = local_t2p_l103_c6600a5705_23
        value_31 = local_t2p_l104_7e36effbcb_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l105_94afa48e74_32 = value_32
        value_34 = local_t2p_l105_94afa48e74_32
        value_35 = local_t2p_l103_c6600a5705_23
        value_36 = local_t2p_l104_7e36effbcb_28
        value_37 = local_t2p_l97_710aa6b62f_1
        value_38 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, "symbols", "symbols", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "isolate", True)
        value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_40, True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l106_ce297db04e_43 = _Cell(value_43)
        value_45 = local_t2p_l106_ce297db04e_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_46, True)
        value_48 = value_47
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_48, True)
        value_50 = local_t2p_l100_b145b592de_5
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        local_t2p_l107_4e12ac27c8_51 = value_51
        value_53 = local_t2p_l98_fb80d8a83a_2._value if not local_t2p_l98_fb80d8a83a_2._state else local_t2p_l98_fb80d8a83a_2.get()
        local_t2p_l108_d9cd7b3475_53 = value_53
        value_55 = local_t2p_l99_92f082e013_3
        local_t2p_l109_9cb708f1bd_55 = value_55
        value_57 = local_t2p_l109_9cb708f1bd_55
        value_58 = value_57.tag
        value_59 = value_58 == 0
        value_60 = value_59
        if not value_59:
            value_61 = local_t2p_l109_9cb708f1bd_55
            value_62 = value_61.tag
            value_63 = value_62 == 1
            value_60 = value_63
        if value_60:
            value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_67 = local_t2p_l98_fb80d8a83a_2._value if not local_t2p_l98_fb80d8a83a_2._state else local_t2p_l98_fb80d8a83a_2.get()
            value_68 = _Cell(value_67)
            value_69 = _Vector([value_68], 1)
            local_t2p_l110_ea352cdc7a_69 = _Cell(value_69)
            value_71 = local_t2p_l110_ea352cdc7a_69
            value_72 = value_71
            value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_65, value_66, value_72, "Symbol", True, True)
            value_64 = value_73
        else:
            value_74 = local_t2p_l109_9cb708f1bd_55
            value_64 = value_74
        value_75 = value_64
        local_t2p_l111_90fcc95819_75 = value_75
        value_77 = local_t2p_l107_4e12ac27c8_51
        value_78 = local_t2p_l108_d9cd7b3475_53
        value_79 = local_t2p_l111_90fcc95819_75
        value_80 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_77, value_78, value_79, True, True)
        value_81 = local_t2p_l111_90fcc95819_75
        value_82 = value_81
        value_83 = value_82
        value_84 = local_t2p_l97_710aa6b62f_1
        local_t2p_l112_d2555c70f0_84 = value_84
        value_86 = local_t2p_l112_d2555c70f0_84
        value_87 = "extend"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_86, value_88, True)
        local_t2p_l113_2af19f2002_89 = value_89
        value_91 = local_t2p_l112_d2555c70f0_84
        value_92 = local_t2p_l113_2af19f2002_89
        value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_91, value_92, True)
        local_t2p_l114_c1b047f1d0_93 = value_93
        value_95 = local_t2p_l114_c1b047f1d0_93
        value_96 = local_t2p_l112_d2555c70f0_84
        value_97 = local_t2p_l113_2af19f2002_89
        value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l115_7d3eede67d_98 = value_98
        value_100 = local_t2p_l115_7d3eede67d_98
        value_101 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_101 = value_101._value if not value_101._state else value_101.get()
        value_102 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_101, "symbols", "symbols", True)
        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "isolate", True)
        value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_103, True)
        value_105 = local_t2p_l100_b145b592de_5
        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
        value_107 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_100, value_104, value_106, True)
        value_108 = local_t2p_l115_7d3eede67d_98
        value_109 = value_108
        value_110 = _Cell(value_109)
        value_111 = _Vector([value_110], 1)
        local_t2p_l116_1b5eaeac14_111 = _Cell(value_111)
        value_113 = local_t2p_l116_1b5eaeac14_111
        value_114 = value_113
        value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_95, value_96, value_97, value_114, True)
        value_116 = value_115
        return value_116
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_117
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60 = False
def fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60"
    if not _by_value:
        local_t2p_l117_eddef7ff3e_0 = local_t2p_l117_eddef7ff3e_0._value if not local_t2p_l117_eddef7ff3e_0._state else local_t2p_l117_eddef7ff3e_0.get()
        local_t2p_l118_0f6ac37989_1 = local_t2p_l118_0f6ac37989_1._value if not local_t2p_l118_0f6ac37989_1._state else local_t2p_l118_0f6ac37989_1.get()
        local_t2p_l119_ee62bc8e3f_2 = local_t2p_l119_ee62bc8e3f_2._value if not local_t2p_l119_ee62bc8e3f_2._state else local_t2p_l119_ee62bc8e3f_2.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_context_ts_t2p_call_60_8c99a72a60 = True
    try:
        value_4 = local_t2p_l117_eddef7ff3e_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l118_0f6ac37989_1
        value_7 = local_t2p_l119_ee62bc8e3f_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l119_ee62bc8e3f_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = fn_vendor_cordis_src_context_ts_t2p_method__0eec8fc0f1(state, value_5, value_6, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6 = False
def fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6"
    if not _by_value:
        local_t2p_l121_e79894b9e9_1 = local_t2p_l121_e79894b9e9_1._value if not local_t2p_l121_e79894b9e9_1._state else local_t2p_l121_e79894b9e9_1.get()
        local_t2p_l123_b768544202_3 = local_t2p_l123_b768544202_3._value if not local_t2p_l123_b768544202_3._state else local_t2p_l123_b768544202_3.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "intercept", False, True)
        local_t2p_l124_90f030d837_5 = value_5
        value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, "normalizeServiceName", "normalizeServiceName", True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l122_6062ad4e09_2._value if not local_t2p_l122_6062ad4e09_2._state else local_t2p_l122_6062ad4e09_2.get()
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l125_dfc203f750_12 = _Cell(value_12)
        value_14 = local_t2p_l125_dfc203f750_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "normalizeServiceName", True, True)
        local_t2p_l126_a538c967b7_16 = value_16
        value_18 = local_t2p_l126_a538c967b7_16
        local_t2p_l122_6062ad4e09_2._value = value_18
        local_t2p_l122_6062ad4e09_2._state = 0
        value_19 = local_t2p_l126_a538c967b7_16
        value_20 = value_19
        value_21 = value_20
        value_22 = local_t2p_l124_90f030d837_5
        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l127_ca7e0756c7_23 = value_23
        value_25 = local_t2p_l127_ca7e0756c7_23
        value_26 = "create"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l128_3a025aedb1_28 = value_28
        value_30 = local_t2p_l127_ca7e0756c7_23
        value_31 = local_t2p_l128_3a025aedb1_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l129_56603719a4_32 = value_32
        value_34 = local_t2p_l129_56603719a4_32
        value_35 = local_t2p_l127_ca7e0756c7_23
        value_36 = local_t2p_l128_3a025aedb1_28
        value_37 = local_t2p_l121_e79894b9e9_1
        value_38 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, "symbols", "symbols", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "intercept", True)
        value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_40, True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l130_57da4bd172_43 = _Cell(value_43)
        value_45 = local_t2p_l130_57da4bd172_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_46, True)
        value_48 = value_47
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_48, True)
        value_50 = local_t2p_l124_90f030d837_5
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        local_t2p_l131_8161343142_51 = value_51
        value_53 = local_t2p_l122_6062ad4e09_2._value if not local_t2p_l122_6062ad4e09_2._state else local_t2p_l122_6062ad4e09_2.get()
        local_t2p_l132_5f21fb8a24_53 = value_53
        value_55 = local_t2p_l123_b768544202_3
        local_t2p_l133_93c8fd8dd5_55 = value_55
        value_57 = local_t2p_l131_8161343142_51
        value_58 = local_t2p_l132_5f21fb8a24_53
        value_59 = local_t2p_l133_93c8fd8dd5_55
        value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_57, value_58, value_59, True, True)
        value_61 = local_t2p_l133_93c8fd8dd5_55
        value_62 = value_61
        value_63 = value_62
        value_64 = local_t2p_l121_e79894b9e9_1
        local_t2p_l134_a802cd0be7_64 = value_64
        value_66 = local_t2p_l134_a802cd0be7_64
        value_67 = "extend"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_66, value_68, True)
        local_t2p_l135_096085a258_69 = value_69
        value_71 = local_t2p_l134_a802cd0be7_64
        value_72 = local_t2p_l135_096085a258_69
        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_71, value_72, True)
        local_t2p_l136_ae846fa7aa_73 = value_73
        value_75 = local_t2p_l136_ae846fa7aa_73
        value_76 = local_t2p_l134_a802cd0be7_64
        value_77 = local_t2p_l135_096085a258_69
        value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l137_81d478ef98_78 = value_78
        value_80 = local_t2p_l137_81d478ef98_78
        value_81 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_81 = value_81._value if not value_81._state else value_81.get()
        value_82 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_81, "symbols", "symbols", True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "intercept", True)
        value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_83, True)
        value_85 = local_t2p_l124_90f030d837_5
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_80, value_84, value_86, True)
        value_88 = local_t2p_l137_81d478ef98_78
        value_89 = value_88
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_90], 1)
        local_t2p_l138_ca7e7b6362_91 = _Cell(value_91)
        value_93 = local_t2p_l138_ca7e7b6362_91
        value_94 = value_93
        value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_75, value_76, value_77, value_94, True)
        value_96 = value_95
        return value_96
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_97
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c = False
def fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
        local_t2p_l141_870182163f_2 = local_t2p_l141_870182163f_2._value if not local_t2p_l141_870182163f_2._state else local_t2p_l141_870182163f_2.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_context_ts_t2p_call_70_3129036e1c = True
    try:
        value_4 = local_t2p_l139_5521bc3a57_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l140_e536a2cffc_1
        value_7 = local_t2p_l141_870182163f_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l141_870182163f_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = fn_vendor_cordis_src_context_ts_t2p_method__ecae2781f6(state, value_5, value_6, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e = False
def fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l146_e0c98ecf34_5 = _Cell(value_5)
        value_7 = local_t2p_l146_e0c98ecf34_5
        value_8 = value_7
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3, local_t2p_l151_9fc4f6207a_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344"
    if not _by_value:
        local_t2p_l147_f90dc91665_0 = local_t2p_l147_f90dc91665_0._value if not local_t2p_l147_f90dc91665_0._state else local_t2p_l147_f90dc91665_0.get()
        local_t2p_l148_6d4368a803_1 = local_t2p_l148_6d4368a803_1._value if not local_t2p_l148_6d4368a803_1._state else local_t2p_l148_6d4368a803_1.get()
        local_t2p_l149_a3697c3e83_2 = local_t2p_l149_a3697c3e83_2._value if not local_t2p_l149_a3697c3e83_2._state else local_t2p_l149_a3697c3e83_2.get()
        local_t2p_l151_9fc4f6207a_4 = local_t2p_l151_9fc4f6207a_4._value if not local_t2p_l151_9fc4f6207a_4._state else local_t2p_l151_9fc4f6207a_4.get()
    try:
        value_6 = local_t2p_l147_f90dc91665_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l151_9fc4f6207a_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l148_6d4368a803_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l149_a3697c3e83_2
        value_13 = _Cell(value_12)
        value_14 = fn_vendor_cordis_src_context_ts_t2p_fn_4011_41f18c1e4e(state, value_7, value_9, value_11, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44 = False
def fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
    global _linked_fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44, unit_14789ed3641d, unit_232313f05355, unit_276400ce220d, unit_2e5ff991553d, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_adc6ddd27694, unit_b692c8740207, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44:
        from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
        local_t2p_l155_a896252f35_4 = value_4
        value_6 = local_t2p_l153_32630c5be0_1
        local_t2p_l156_cfe87aebb9_6 = value_6
        value_8 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "symbols", "symbols", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "isolate", True)
        local_t2p_l157_50fb04dc1b_10 = value_10
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l158_d72a5b5a82_12 = value_12
        value_14 = local_t2p_l158_d72a5b5a82_12
        value_15 = "create"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l159_6525af1b89_17 = value_17
        value_19 = local_t2p_l158_d72a5b5a82_12
        value_20 = local_t2p_l159_6525af1b89_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l160_dba3228c45_21 = value_21
        value_23 = local_t2p_l160_dba3228c45_21
        value_24 = local_t2p_l158_d72a5b5a82_12
        value_25 = local_t2p_l159_6525af1b89_17
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l161_56399994a4_28 = _Cell(value_28)
        value_30 = local_t2p_l161_56399994a4_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_31, True)
        value_33 = value_32
        local_t2p_l162_8080691cd2_33 = value_33
        value_35 = local_t2p_l156_cfe87aebb9_6
        value_36 = local_t2p_l157_50fb04dc1b_10
        value_37 = local_t2p_l162_8080691cd2_33
        value_38 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_35, value_36, value_37, True, True)
        value_39 = local_t2p_l162_8080691cd2_33
        value_40 = value_39
        value_41 = value_40
        value_42 = local_t2p_l153_32630c5be0_1
        local_t2p_l163_2b47db7f96_42 = value_42
        value_44 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_44, "symbols", "symbols", True)
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "intercept", True)
        local_t2p_l164_eedf7b2887_46 = value_46
        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l165_e9f40e69ab_48 = value_48
        value_50 = local_t2p_l165_e9f40e69ab_48
        value_51 = "create"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l166_17780fbaaa_53 = value_53
        value_55 = local_t2p_l165_e9f40e69ab_48
        value_56 = local_t2p_l166_17780fbaaa_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l167_539316a31d_57 = value_57
        value_59 = local_t2p_l167_539316a31d_57
        value_60 = local_t2p_l165_e9f40e69ab_48
        value_61 = local_t2p_l166_17780fbaaa_53
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l168_b0cb593167_64 = _Cell(value_64)
        value_66 = local_t2p_l168_b0cb593167_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_67, True)
        value_69 = value_68
        local_t2p_l169_cfb1510321_69 = value_69
        value_71 = local_t2p_l163_2b47db7f96_42
        value_72 = local_t2p_l164_eedf7b2887_46
        value_73 = local_t2p_l169_cfb1510321_69
        value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_71, value_72, value_73, True, True)
        value_75 = local_t2p_l169_cfb1510321_69
        value_76 = value_75
        value_77 = value_76
        value_78 = local_t2p_l155_a896252f35_4
        value_79 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Proxy", True, True)
        value_80 = local_t2p_l153_32630c5be0_1
        value_81 = _Cell(value_80)
        value_82 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_82 = value_82._value if not value_82._state else value_82.get()
        value_83 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_82, "ReflectService", "ReflectService", True)
        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "handler", True)
        value_85 = _Cell(value_84)
        value_86 = _Vector([value_81, value_85], 2)
        local_t2p_l170_ee05324780_86 = _Cell(value_86)
        value_88 = local_t2p_l170_ee05324780_86
        value_89 = value_88
        value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_79, value_89, True)
        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_90, True)
        value_92 = local_t2p_l153_32630c5be0_1
        local_t2p_l171_a234491217_92 = value_92
        value_94 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_94 = value_94._value if not value_94._state else value_94.get()
        value_95 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_94, "symbols", "symbols", True)
        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "root", True)
        local_t2p_l172_329f1406cf_96 = value_96
        value_98 = local_t2p_l155_a896252f35_4
        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
        local_t2p_l173_06567c6827_99 = value_99
        value_101 = local_t2p_l171_a234491217_92
        value_102 = local_t2p_l172_329f1406cf_96
        value_103 = local_t2p_l173_06567c6827_99
        value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_101, value_102, value_103, True, True)
        value_105 = local_t2p_l173_06567c6827_99
        value_106 = value_105
        value_107 = value_106
        value_108 = local_t2p_l153_32630c5be0_1
        local_t2p_l174_40543aba3e_108 = value_108
        value_110 = "baseUrl"
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        local_t2p_l175_9a4619eb6b_111 = value_111
        value_113 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l176_e12fe5541c_113 = value_113
        value_115 = local_t2p_l174_40543aba3e_108
        value_116 = local_t2p_l175_9a4619eb6b_111
        value_117 = local_t2p_l176_e12fe5541c_113
        value_118 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_115, value_116, value_117, True, True)
        value_119 = local_t2p_l176_e12fe5541c_113
        value_120 = value_119
        value_121 = value_120
        value_122 = local_t2p_l153_32630c5be0_1
        local_t2p_l177_6943ff4e80_122 = value_122
        value_124 = "fiber"
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
        local_t2p_l178_3fae759af4_125 = value_125
        value_127 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_127 = value_127._value if not value_127._state else value_127.get()
        value_128 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_127, "Fiber", "Fiber", True)
        value_129 = local_t2p_l155_a896252f35_4
        value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129, True)
        value_131 = _Cell(value_130)
        value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l179_3f91bb9e57_132 = value_132
        value_134 = local_t2p_l179_3f91bb9e57_132
        value_135 = value_134
        value_136 = _Cell(value_135)
        value_137 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l180_1b5db7117d_137 = value_137
        value_139 = local_t2p_l180_1b5db7117d_137
        value_140 = "create"
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
        value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_139, value_141, True)
        local_t2p_l181_d33c509333_142 = value_142
        value_144 = local_t2p_l180_1b5db7117d_137
        value_145 = local_t2p_l181_d33c509333_142
        value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_144, value_145, True)
        local_t2p_l182_cadb927072_146 = value_146
        value_148 = local_t2p_l182_cadb927072_146
        value_149 = local_t2p_l180_1b5db7117d_137
        value_150 = local_t2p_l181_d33c509333_142
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_152 = _Cell(value_151)
        value_153 = _Vector([value_152], 1)
        local_t2p_l183_c8ce4b4dfb_153 = _Cell(value_153)
        value_155 = local_t2p_l183_c8ce4b4dfb_153
        value_156 = value_155
        value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_148, value_149, value_150, value_156, True)
        value_158 = value_157
        value_159 = _Cell(value_158)
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_161 = _Cell(value_160)
        value_162 = local_t2p_l152_3241db987f_0
        value_163 = _Cell(value_162)
        def value_164(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_165 = capture0._value if not capture0._state else capture0.get()
                value_166 = _Cell(value_165)
                return value_164(value_166)
            return _Function(fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_call_40_52c982f344), (state, capture0,))
        value_167 = value_164(value_163)
        value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_167, True)
        value_169 = _Cell(value_168)
        value_170 = _Vector([value_131, value_136, value_159, value_161, value_169], 5)
        local_t2p_l184_b59a86a168_170 = _Cell(value_170)
        value_172 = local_t2p_l184_b59a86a168_170
        value_173 = value_172
        value_174 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_128, value_173, True)
        local_t2p_l185_cf50a3ed13_174 = value_174
        value_176 = local_t2p_l177_6943ff4e80_122
        value_177 = local_t2p_l178_3fae759af4_125
        value_178 = local_t2p_l185_cf50a3ed13_174
        value_179 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_176, value_177, value_178, True, True)
        value_180 = local_t2p_l185_cf50a3ed13_174
        value_181 = value_180
        value_182 = value_181
        value_183 = local_t2p_l153_32630c5be0_1
        local_t2p_l186_9ff616a9ae_183 = value_183
        value_185 = "reflect"
        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
        local_t2p_l187_a8ac76b31e_186 = value_186
        value_188 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_188 = value_188._value if not value_188._state else value_188.get()
        value_189 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_188, "ReflectService", "ReflectService", True)
        value_190 = local_t2p_l155_a896252f35_4
        value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190, True)
        value_192 = _Cell(value_191)
        value_193 = _Vector([value_192], 1)
        local_t2p_l188_42f5e9db0d_193 = _Cell(value_193)
        value_195 = local_t2p_l188_42f5e9db0d_193
        value_196 = value_195
        value_197 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_189, value_196, True)
        local_t2p_l189_8a5c294126_197 = value_197
        value_199 = local_t2p_l186_9ff616a9ae_183
        value_200 = local_t2p_l187_a8ac76b31e_186
        value_201 = local_t2p_l189_8a5c294126_197
        value_202 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_199, value_200, value_201, True, True)
        value_203 = local_t2p_l189_8a5c294126_197
        value_204 = value_203
        value_205 = value_204
        value_206 = local_t2p_l153_32630c5be0_1
        local_t2p_l190_f685e4f0ec_206 = value_206
        value_208 = "registry"
        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
        local_t2p_l191_cb775d94fb_209 = value_209
        value_211 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d
        value_211 = value_211._value if not value_211._state else value_211.get()
        value_212 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_211, "RegistryService", "RegistryService", True)
        value_213 = local_t2p_l155_a896252f35_4
        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213, True)
        value_215 = _Cell(value_214)
        value_216 = _Vector([value_215], 1)
        local_t2p_l192_b4c235048b_216 = _Cell(value_216)
        value_218 = local_t2p_l192_b4c235048b_216
        value_219 = value_218
        value_220 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_212, value_219, True)
        local_t2p_l193_447a231ebb_220 = value_220
        value_222 = local_t2p_l190_f685e4f0ec_206
        value_223 = local_t2p_l191_cb775d94fb_209
        value_224 = local_t2p_l193_447a231ebb_220
        value_225 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_222, value_223, value_224, True, True)
        value_226 = local_t2p_l193_447a231ebb_220
        value_227 = value_226
        value_228 = value_227
        value_229 = local_t2p_l153_32630c5be0_1
        local_t2p_l194_cfeac37c04_229 = value_229
        value_231 = "events"
        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
        local_t2p_l195_c327a541d6_232 = value_232
        value_234 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_234 = value_234._value if not value_234._state else value_234.get()
        value_235 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_234, "EventsService", "EventsService", True)
        value_236 = local_t2p_l155_a896252f35_4
        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
        value_238 = _Cell(value_237)
        value_239 = _Vector([value_238], 1)
        local_t2p_l196_c7afb23433_239 = _Cell(value_239)
        value_241 = local_t2p_l196_c7afb23433_239
        value_242 = value_241
        value_243 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_235, value_242, True)
        local_t2p_l197_205f8a75d2_243 = value_243
        value_245 = local_t2p_l194_cfeac37c04_229
        value_246 = local_t2p_l195_c327a541d6_232
        value_247 = local_t2p_l197_205f8a75d2_243
        value_248 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_245, value_246, value_247, True, True)
        value_249 = local_t2p_l197_205f8a75d2_243
        value_250 = value_249
        value_251 = value_250
        value_252 = local_t2p_l153_32630c5be0_1
        local_t2p_l198_da5bf2b888_252 = value_252
        value_254 = "logger"
        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
        local_t2p_l199_7c77063e68_255 = value_255
        value_257 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_257 = value_257._value if not value_257._state else value_257.get()
        value_258 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_257, "LoggerService", "LoggerService", True)
        value_259 = local_t2p_l155_a896252f35_4
        value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259, True)
        value_261 = _Cell(value_260)
        value_262 = _Vector([value_261], 1)
        local_t2p_l200_41909c15b8_262 = _Cell(value_262)
        value_264 = local_t2p_l200_41909c15b8_262
        value_265 = value_264
        value_266 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_258, value_265, True)
        local_t2p_l201_6cec617665_266 = value_266
        value_268 = local_t2p_l198_da5bf2b888_252
        value_269 = local_t2p_l199_7c77063e68_255
        value_270 = local_t2p_l201_6cec617665_266
        value_271 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_268, value_269, value_270, True, True)
        value_272 = local_t2p_l201_6cec617665_266
        value_273 = value_272
        value_274 = value_273
        value_275 = local_t2p_l153_32630c5be0_1
        value_276 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_275, "reflect", True)
        local_t2p_l202_29620d5fd4_276 = value_276
        value_278 = local_t2p_l202_29620d5fd4_276
        value_279 = "namespace"
        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
        value_281 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_278, value_280, True)
        local_t2p_l203_4e0e49947a_281 = value_281
        value_283 = local_t2p_l202_29620d5fd4_276
        value_284 = local_t2p_l203_4e0e49947a_281
        value_285 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_283, value_284, True)
        local_t2p_l204_5d2babe075_285 = value_285
        value_287 = local_t2p_l204_5d2babe075_285
        value_288 = local_t2p_l202_29620d5fd4_276
        value_289 = local_t2p_l203_4e0e49947a_281
        value_290 = "std"
        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
        value_292 = _Cell(value_291)
        value_293 = _Vector([value_292], 1)
        local_t2p_l205_1523613f66_293 = _Cell(value_293)
        value_295 = local_t2p_l205_1523613f66_293
        value_296 = value_295
        value_297 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_287, value_288, value_289, value_296, True)
        value_298 = value_297
        value_299 = local_t2p_l153_32630c5be0_1
        value_300 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_299, "fiber", True)
        value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_300, "_disposables", True)
        local_t2p_l206_5d7f623191_301 = value_301
        value_303 = local_t2p_l206_5d7f623191_301
        value_304 = "clear"
        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
        value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_303, value_305, True)
        local_t2p_l207_f203ca8f52_306 = value_306
        value_308 = local_t2p_l206_5d7f623191_301
        value_309 = local_t2p_l207_f203ca8f52_306
        value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_308, value_309, True)
        local_t2p_l208_22c452a454_310 = value_310
        value_312 = local_t2p_l208_22c452a454_310
        value_313 = local_t2p_l206_5d7f623191_301
        value_314 = local_t2p_l207_f203ca8f52_306
        value_315 = _Vector([], 0)
        local_t2p_l209_724b6680cc_315 = _Cell(value_315)
        value_317 = local_t2p_l209_724b6680cc_315
        value_318 = value_317
        value_319 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_312, value_313, value_314, value_318, True)
        value_320 = value_319
        value_321 = local_t2p_l155_a896252f35_4
        value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321, True)
        return value_322
        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_323
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce(state, local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, local_t2p_l213_82c75efeee_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_constru_975c47dbce"
    if not _by_value:
        local_t2p_l210_0f00f135c2_0 = local_t2p_l210_0f00f135c2_0._value if not local_t2p_l210_0f00f135c2_0._state else local_t2p_l210_0f00f135c2_0.get()
        local_t2p_l211_804722c2e7_1 = local_t2p_l211_804722c2e7_1._value if not local_t2p_l211_804722c2e7_1._state else local_t2p_l211_804722c2e7_1.get()
        local_t2p_l213_82c75efeee_3 = local_t2p_l213_82c75efeee_3._value if not local_t2p_l213_82c75efeee_3._state else local_t2p_l213_82c75efeee_3.get()
    try:
        value_5 = local_t2p_l210_0f00f135c2_0
        value_6 = local_t2p_l211_804722c2e7_1
        value_7 = local_t2p_l213_82c75efeee_3
        value_8 = _Cell(value_7)
        value_9 = fn_vendor_cordis_src_context_ts_t2p_ctor_22_862ec83b44(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_context_ts_t2p_module__1d9ee31fed(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__1d9ee31fed"
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_export__06c9cfa26a"
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_context_ts_Context_224_4026dc848b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_context_ts__initializa_140c9d9589 = False
def fn_vendor_cordis_src_context_ts__initializa_140c9d9589(state) -> None:
    "Generated function: fn_vendor_cordis_src_context_ts__initializa_140c9d9589"
    global _linked_fn_vendor_cordis_src_context_ts__initializa_140c9d9589, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts__initializa_140c9d9589:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts__initializa_140c9d9589 = True
    try:
        value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__2c1142bd50), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__ee19e962e9), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__d2d9b09617), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9, invoke, clone, state._function_code(fn_vendor_cordis_src_context_ts_t2p_module__86bc7583d9), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cordis/src/context.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_Context_224_74d84df973 = False
def fn_vendor_cordis_src_context_ts_Context_224_74d84df973(state):
    "Generated function: fn_vendor_cordis_src_context_ts_Context_224_74d84df973"
    global _linked_fn_vendor_cordis_src_context_ts_Context_224_74d84df973, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_Context_224_74d84df973:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_Context_224_74d84df973 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Context", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943 = False
def fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943(state):
    "Generated function: fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943"
    global _linked_fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_context_ts_t2p_module__e7c9b87943 = True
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

def fn_vendor_cordis_src_context_ts__initializa_3c56ef4e4d(state) -> None:
    "Generated function: fn_vendor_cordis_src_context_ts__initializa_3c56ef4e4d"
    try:
        value_1 = fn_vendor_cordis_src_context_ts__initializa_140c9d9589(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
