# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693(state) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693, unit_0318d9b8e7b9, unit_17c2fe8cd71e, unit_1e1d5992a89a, unit_22cf4059b657, unit_232313f05355, unit_486a33170457, unit_4d89f1d7a209, unit_51fda80c043a, unit_633a2436f9b6, unit_73e301235121, unit_7b3fe7ddb961, unit_7e146a847f0c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_af5f5a333bcf, unit_b692c8740207, unit_bfeebae9a157, unit_d79bc5f7d0bd, unit_e52c2eb7c37a, unit_eadacdd80e84, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__08d5a7f693 = True
    try:
        value_1 = state.global_vendor_cordis_src_reflect_ts_RESERVED_WO_67076d79f3
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = "prototype"
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2,))
        value_4 = _Cell(value_3)
        value_5 = "then"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_4, value_7], 2)
        local_t2p_l87_b8501ed3b0_8 = _Cell(value_8)
        value_10 = local_t2p_l87_b8501ed3b0_8
        value_11 = value_10
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_12, True)
        value_14 = state.global_vendor_cordis_src_reflect_ts_NamespaceHa_b9c0c29c43
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "NamespaceHandler", False, True)
        local_t2p_l88_53a4f681e3_15 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l89_8ab40717a2_17 = value_17
        value_19 = local_t2p_l88_53a4f681e3_15
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = local_t2p_l89_8ab40717a2_17
        value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "NamespaceHandler", value_24, value_25, True)
        local_t2p_l90_7eadb0def4_26 = value_26
        value_28 = local_t2p_l90_7eadb0def4_26
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "prototype", True)
        local_t2p_l91_73f9084c56_29 = value_29
        value_31 = local_t2p_l91_73f9084c56_29
        value_32 = local_t2p_l88_53a4f681e3_15
        value_33 = _Cell(value_32)
        def value_34(capture0):
            def invoke(argument1, argument2):
                return unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_35 = capture0._value if not capture0._state else capture0.get()
                value_36 = _Cell(value_35)
                return value_34(value_36)
            return _Function(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f, invoke, clone, state._function_code(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f), (state, capture0,))
        value_37 = value_34(value_33)
        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "get", 2.0, value_37, True)
        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_31, "get", value_38, True)
        value_40 = local_t2p_l91_73f9084c56_29
        value_41 = local_t2p_l88_53a4f681e3_15
        value_42 = _Cell(value_41)
        def value_43(capture0):
            def invoke(argument1, argument2):
                return unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _Cell(value_44)
                return value_43(value_45)
            return _Function(unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60, invoke, clone, state._function_code(unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60), (state, capture0,))
        value_46 = value_43(value_42)
        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "set", 3.0, value_46, True)
        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_40, "set", value_47, True)
        value_49 = local_t2p_l91_73f9084c56_29
        value_50 = local_t2p_l88_53a4f681e3_15
        value_51 = _Cell(value_50)
        def value_52(capture0):
            def invoke(argument1, argument2):
                return unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_53 = capture0._value if not capture0._state else capture0.get()
                value_54 = _Cell(value_53)
                return value_52(value_54)
            return _Function(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39, invoke, clone, state._function_code(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39), (state, capture0,))
        value_55 = value_52(value_51)
        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "has", 2.0, value_55, True)
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_49, "has", value_56, True)
        value_58 = local_t2p_l88_53a4f681e3_15
        value_59 = local_t2p_l90_7eadb0def4_26
        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_59, True)
        value_61 = local_t2p_l90_7eadb0def4_26
        value_62 = value_61
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_62, True)
        value_64 = state.global_vendor_cordis_src_reflect_ts_ReflectServ_4822bc7caa
        value_64 = value_64._value if not value_64._state else value_64.get()
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ReflectService", False, True)
        local_t2p_l92_887e886a3b_65 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l93_bae8f70828_67 = value_67
        value_69 = local_t2p_l92_887e886a3b_65
        value_70 = _Cell(value_69)
        def value_71(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_72 = capture0._value if not capture0._state else capture0.get()
                value_73 = _Cell(value_72)
                return value_71(value_73)
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24), (state, capture0,))
        value_74 = value_71(value_70)
        value_75 = local_t2p_l93_bae8f70828_67
        value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "ReflectService", value_74, value_75, True)
        local_t2p_l94_457d2acd90_76 = value_76
        value_78 = local_t2p_l94_457d2acd90_76
        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "prototype", True)
        local_t2p_l95_83189293b8_79 = value_79
        value_81 = local_t2p_l95_83189293b8_79
        value_82 = local_t2p_l92_887e886a3b_65
        value_83 = _Cell(value_82)
        def value_84(capture0):
            def invoke(argument1, argument2):
                return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _Cell(value_85)
                return value_84(value_86)
            return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_11_a3c4570f17), (state, capture0,))
        value_87 = value_84(value_83)
        value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "get", 1.0, value_87, True)
        value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_81, "get", value_88, True)
        value_90 = local_t2p_l95_83189293b8_79
        value_91 = local_t2p_l92_887e886a3b_65
        value_92 = _Cell(value_91)
        def value_93(capture0):
            def invoke(argument1, argument2):
                return unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_94 = capture0._value if not capture0._state else capture0.get()
                value_95 = _Cell(value_94)
                return value_93(value_95)
            return _Function(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0, invoke, clone, state._function_code(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0), (state, capture0,))
        value_96 = value_93(value_92)
        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_getImpl", 1.0, value_96, True)
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_90, "_getImpl", value_97, True)
        value_99 = local_t2p_l95_83189293b8_79
        value_100 = local_t2p_l92_887e886a3b_65
        value_101 = _Cell(value_100)
        def value_102(capture0):
            def invoke(argument1, argument2):
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_103 = capture0._value if not capture0._state else capture0.get()
                value_104 = _Cell(value_103)
                return value_102(value_104)
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_12_994a13fe22), (state, capture0,))
        value_105 = value_102(value_101)
        value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "set", 3.0, value_105, True)
        value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_99, "set", value_106, True)
        value_108 = local_t2p_l95_83189293b8_79
        value_109 = local_t2p_l92_887e886a3b_65
        value_110 = _Cell(value_109)
        def value_111(capture0):
            def invoke(argument1, argument2):
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_112 = capture0._value if not capture0._state else capture0.get()
                value_113 = _Cell(value_112)
                return value_111(value_113)
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9), (state, capture0,))
        value_114 = value_111(value_110)
        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "provide", 3.0, value_114, True)
        value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_108, "provide", value_115, True)
        value_117 = local_t2p_l95_83189293b8_79
        value_118 = local_t2p_l92_887e886a3b_65
        value_119 = _Cell(value_118)
        def value_120(capture0):
            def invoke(argument1, argument2):
                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_121 = capture0._value if not capture0._state else capture0.get()
                value_122 = _Cell(value_121)
                return value_120(value_122)
            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4), (state, capture0,))
        value_123 = value_120(value_119)
        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "notify", 1.0, value_123, True)
        value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_117, "notify", value_124, True)
        value_126 = local_t2p_l95_83189293b8_79
        value_127 = local_t2p_l92_887e886a3b_65
        value_128 = _Cell(value_127)
        def value_129(capture0):
            def invoke(argument1, argument2):
                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_130 = capture0._value if not capture0._state else capture0.get()
                value_131 = _Cell(value_130)
                return value_129(value_131)
            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_16_2c582de652), (state, capture0,))
        value_132 = value_129(value_128)
        value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "accessor", 2.0, value_132, True)
        value_134 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_126, "accessor", value_133, True)
        value_135 = local_t2p_l95_83189293b8_79
        value_136 = local_t2p_l92_887e886a3b_65
        value_137 = _Cell(value_136)
        def value_138(capture0):
            def invoke(argument1, argument2):
                return unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_139 = capture0._value if not capture0._state else capture0.get()
                value_140 = _Cell(value_139)
                return value_138(value_140)
            return _Function(unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a, invoke, clone, state._function_code(unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_call_17_31ff98de6a), (state, capture0,))
        value_141 = value_138(value_137)
        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "namespace", 1.0, value_141, True)
        value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_135, "namespace", value_142, True)
        value_144 = local_t2p_l95_83189293b8_79
        value_145 = local_t2p_l92_887e886a3b_65
        value_146 = _Cell(value_145)
        def value_147(capture0):
            def invoke(argument1, argument2):
                return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_148 = capture0._value if not capture0._state else capture0.get()
                value_149 = _Cell(value_148)
                return value_147(value_149)
            return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1), (state, capture0,))
        value_150 = value_147(value_146)
        value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "mixin", 2.0, value_150, True)
        value_152 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_144, "mixin", value_151, True)
        value_153 = local_t2p_l95_83189293b8_79
        value_154 = local_t2p_l92_887e886a3b_65
        value_155 = _Cell(value_154)
        def value_156(capture0):
            def invoke(argument1, argument2):
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_157 = capture0._value if not capture0._state else capture0.get()
                value_158 = _Cell(value_157)
                return value_156(value_158)
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_19_144c5e24f6), (state, capture0,))
        value_159 = value_156(value_155)
        value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "trace", 1.0, value_159, True)
        value_161 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_153, "trace", value_160, True)
        value_162 = local_t2p_l95_83189293b8_79
        value_163 = local_t2p_l92_887e886a3b_65
        value_164 = _Cell(value_163)
        def value_165(capture0):
            def invoke(argument1, argument2):
                return unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_166 = capture0._value if not capture0._state else capture0.get()
                value_167 = _Cell(value_166)
                return value_165(value_167)
            return _Function(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8, invoke, clone, state._function_code(unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8), (state, capture0,))
        value_168 = value_165(value_164)
        value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "bind", 1.0, value_168, True)
        value_170 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_162, "bind", value_169, True)
        value_171 = local_t2p_l92_887e886a3b_65
        value_172 = local_t2p_l94_457d2acd90_76
        value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_171, value_172, True)
        value_174 = local_t2p_l94_457d2acd90_76
        local_t2p_l96_15cb31a92e_174 = value_174
        value_176 = local_t2p_l94_457d2acd90_76
        value_177 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l97_710aa6b62f_177 = value_177
        value_179 = local_t2p_l97_710aa6b62f_177
        value_180 = local_t2p_l92_887e886a3b_65
        value_181 = _Cell(value_180)
        def value_182(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_183 = capture0._value if not capture0._state else capture0.get()
                value_184 = _Cell(value_183)
                return value_182(value_184)
            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2), (state, capture0,))
        value_185 = value_182(value_181)
        value_186 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 3.0, "", False, True, value_185, True)
        value_187 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "get", value_186, True)
        value_188 = local_t2p_l97_710aa6b62f_177
        value_189 = local_t2p_l92_887e886a3b_65
        value_190 = _Cell(value_189)
        def value_191(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_192 = capture0._value if not capture0._state else capture0.get()
                value_193 = _Cell(value_192)
                return value_191(value_193)
            return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_call_98_fe115dce99), (state, capture0,))
        value_194 = value_191(value_190)
        value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 4.0, "", False, True, value_194, True)
        value_196 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_188, "set", value_195, True)
        value_197 = local_t2p_l97_710aa6b62f_177
        value_198 = local_t2p_l92_887e886a3b_65
        value_199 = _Cell(value_198)
        def value_200(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_201 = capture0._value if not capture0._state else capture0.get()
                value_202 = _Cell(value_201)
                return value_200(value_202)
            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49), (state, capture0,))
        value_203 = value_200(value_199)
        value_204 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "has", 2.0, "", False, True, value_203, True)
        value_205 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_197, "has", value_204, True)
        value_206 = local_t2p_l97_710aa6b62f_177
        value_207 = value_206
        value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_176, "handler", value_207, True)
        value_209 = local_t2p_l94_457d2acd90_76
        value_210 = value_209
        value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_210, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, local_t2p_l378_4cbf8bf8ea_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e"
    if not _by_value:
        local_t2p_l374_9ec5c4477e_0 = local_t2p_l374_9ec5c4477e_0._value if not local_t2p_l374_9ec5c4477e_0._state else local_t2p_l374_9ec5c4477e_0.get()
        local_t2p_l375_d66d67585e_1 = local_t2p_l375_d66d67585e_1._value if not local_t2p_l375_d66d67585e_1._state else local_t2p_l375_d66d67585e_1.get()
        local_t2p_l376_fb16f85676_2 = local_t2p_l376_fb16f85676_2._value if not local_t2p_l376_fb16f85676_2._state else local_t2p_l376_fb16f85676_2.get()
        local_t2p_l377_3c3776ac74_3 = local_t2p_l377_3c3776ac74_3._value if not local_t2p_l377_3c3776ac74_3._state else local_t2p_l377_3c3776ac74_3.get()
        local_t2p_l378_4cbf8bf8ea_4 = local_t2p_l378_4cbf8bf8ea_4._value if not local_t2p_l378_4cbf8bf8ea_4._state else local_t2p_l378_4cbf8bf8ea_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e, unit_486a33170457, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_fbc1f1fa9e = True
    try:
        value_6 = local_t2p_l378_4cbf8bf8ea_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "fiber", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "provisions", True)
        local_t2p_l379_bc5cb47596_10 = value_10
        value_12 = local_t2p_l379_bc5cb47596_10
        value_13 = "delete"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l380_2a14d53fa9_15 = value_15
        value_17 = local_t2p_l379_bc5cb47596_10
        value_18 = local_t2p_l380_2a14d53fa9_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l381_1f63369ed3_19 = value_19
        value_21 = local_t2p_l381_1f63369ed3_19
        value_22 = local_t2p_l379_bc5cb47596_10
        value_23 = local_t2p_l380_2a14d53fa9_15
        value_24 = local_t2p_l376_fb16f85676_2
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l382_eec980ca0d_27 = _Cell(value_27)
        value_29 = local_t2p_l382_eec980ca0d_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_30, True)
        value_32 = value_31
        value_33 = local_t2p_l378_4cbf8bf8ea_4
        value_34 = local_t2p_l374_9ec5c4477e_0
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l375_d66d67585e_1
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l376_fb16f85676_2
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l377_3c3776ac74_3
        value_41 = _Cell(value_40)
        def value_42(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                value_46 = capture1._value if not capture1._state else capture1.get()
                value_47 = _Cell(value_46)
                value_48 = capture2._value if not capture2._state else capture2.get()
                value_49 = _Cell(value_48)
                value_50 = capture3._value if not capture3._state else capture3.get()
                value_51 = _Cell(value_50)
                return value_42(value_45, value_47, value_49, value_51)
            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e), (state, capture0, capture1, capture2, capture3,))
        value_52 = value_42(value_35, value_37, value_39, value_41)
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_52, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9(state, local_t2p_l712_bf83713cf2_0, local_t2p_l713_5ca124dbfe_1, local_t2p_l714_8cfc59fefb_2, local_t2p_l715_cfe8407563_3, local_t2p_l716_627dc18c6e_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9"
    if not _by_value:
        local_t2p_l716_627dc18c6e_4 = local_t2p_l716_627dc18c6e_4._value if not local_t2p_l716_627dc18c6e_4._state else local_t2p_l716_627dc18c6e_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9 = True
    try:
        value_6 = local_t2p_l716_627dc18c6e_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92(state, local_t2p_l771_ef86241590_0, local_t2p_l772_01e028b4d2_1, local_t2p_l773_25a2d54c13_2, local_t2p_l774_f1bfee5ad1_3, local_t2p_l775_706758f197_4, local_t2p_l776_8a3d472d54_5, local_t2p_l777_73013fae5a_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92"
    if not _by_value:
        local_t2p_l771_ef86241590_0 = local_t2p_l771_ef86241590_0._value if not local_t2p_l771_ef86241590_0._state else local_t2p_l771_ef86241590_0.get()
        local_t2p_l772_01e028b4d2_1 = local_t2p_l772_01e028b4d2_1._value if not local_t2p_l772_01e028b4d2_1._state else local_t2p_l772_01e028b4d2_1.get()
        local_t2p_l773_25a2d54c13_2 = local_t2p_l773_25a2d54c13_2._value if not local_t2p_l773_25a2d54c13_2._state else local_t2p_l773_25a2d54c13_2.get()
        local_t2p_l774_f1bfee5ad1_3 = local_t2p_l774_f1bfee5ad1_3._value if not local_t2p_l774_f1bfee5ad1_3._state else local_t2p_l774_f1bfee5ad1_3.get()
        local_t2p_l775_706758f197_4 = local_t2p_l775_706758f197_4._value if not local_t2p_l775_706758f197_4._state else local_t2p_l775_706758f197_4.get()
        local_t2p_l776_8a3d472d54_5 = local_t2p_l776_8a3d472d54_5._value if not local_t2p_l776_8a3d472d54_5._state else local_t2p_l776_8a3d472d54_5.get()
        local_t2p_l777_73013fae5a_6 = local_t2p_l777_73013fae5a_6._value if not local_t2p_l777_73013fae5a_6._state else local_t2p_l777_73013fae5a_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92, unit_51fda80c043a, unit_bfeebae9a157
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92 = True
    try:
        value_8 = local_t2p_l771_ef86241590_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l772_01e028b4d2_1
        value_11 = local_t2p_l773_25a2d54c13_2
        value_12 = local_t2p_l777_73013fae5a_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l774_f1bfee5ad1_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l775_706758f197_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l776_8a3d472d54_5
        value_19 = local_t2p_l777_73013fae5a_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l777_73013fae5a_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = local_t2p_l777_73013fae5a_6
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 2.0, True)
        value_25 = unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_fn_1861_c3598b6e0c(state, value_9, value_10, value_11, value_13, value_15, value_17, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0(state, local_t2p_l909_909fbe256a_0, local_t2p_l910_a5cac83124_1, local_t2p_l911_219720eed0_2, local_t2p_l912_0f23a44815_3, local_t2p_l913_fad8ad5d81_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0"
    if not _by_value:
        local_t2p_l909_909fbe256a_0 = local_t2p_l909_909fbe256a_0._value if not local_t2p_l909_909fbe256a_0._state else local_t2p_l909_909fbe256a_0.get()
        local_t2p_l910_a5cac83124_1 = local_t2p_l910_a5cac83124_1._value if not local_t2p_l910_a5cac83124_1._state else local_t2p_l910_a5cac83124_1.get()
        local_t2p_l911_219720eed0_2 = local_t2p_l911_219720eed0_2._value if not local_t2p_l911_219720eed0_2._state else local_t2p_l911_219720eed0_2.get()
        local_t2p_l912_0f23a44815_3 = local_t2p_l912_0f23a44815_3._value if not local_t2p_l912_0f23a44815_3._state else local_t2p_l912_0f23a44815_3.get()
        local_t2p_l913_fad8ad5d81_4 = local_t2p_l913_fad8ad5d81_4._value if not local_t2p_l913_fad8ad5d81_4._state else local_t2p_l913_fad8ad5d81_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0, unit_a28d0c353178, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_3ff2ac90f0 = True
    try:
        value_6 = local_t2p_l913_fad8ad5d81_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, "entries_17914", "entries", False, True)
        value_8 = local_t2p_l913_fad8ad5d81_4
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, "getTarget_18015", "getTarget", False, True)
        value_10 = local_t2p_l913_fad8ad5d81_4
        value_11 = local_t2p_l909_909fbe256a_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l910_a5cac83124_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l911_219720eed0_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l912_0f23a44815_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                return value_19(value_22, value_25, value_27, value_29)
            return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_47cf3eb359), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value
