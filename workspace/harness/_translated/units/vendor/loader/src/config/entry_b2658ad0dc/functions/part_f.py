# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0(state) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0, unit_02bafc4f24fa, unit_28da8ff7f522, unit_2ba5cc3acfc5, unit_4d89f1d7a209, unit_5050791fda55, unit_51fda80c043a, unit_5286cd2fb179, unit_61a42b034eaa, unit_73e301235121, unit_74c57addc6ff, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_cccee44d9889, unit_d79bc5f7d0bd, unit_de9cf03b56cf, unit_f2de9e85d636, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_e as unit_28da8ff7f522
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0 = True
    try:
        value_1 = state.global_vendor_loader_src_config_entry_ts_Entry__e5ad9c4023
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Entry", False, True)
        local_t2p_l53_5fc9cb59f5_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l54_0591951947_4 = value_4
        value_6 = local_t2p_l53_5fc9cb59f5_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_co_df1f5fb629), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l54_0591951947_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Entry", value_11, value_12, True)
        local_t2p_l55_88de113ff7_13 = value_13
        value_15 = local_t2p_l55_88de113ff7_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l56_3eec12e389_16 = value_16
        value_18 = local_t2p_l55_88de113ff7_13
        value_19 = local_t2p_l53_5fc9cb59f5_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "merge", 2.0, value_24, True)
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_18, "merge", value_25, True)
        value_27 = local_t2p_l56_3eec12e389_16
        value_28 = local_t2p_l53_5fc9cb59f5_2
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1, argument2):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_70a890e9d7), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_33, True)
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_27, "context", value_34, value_35, False, True)
        value_37 = local_t2p_l56_3eec12e389_16
        value_38 = local_t2p_l53_5fc9cb59f5_2
        value_39 = _Cell(value_38)
        def value_40(capture0):
            def invoke(argument1, argument2):
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                return value_40(value_42)
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332), (state, capture0,))
        value_43 = value_40(value_39)
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_43, True)
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_37, "id", value_44, value_45, False, True)
        value_47 = local_t2p_l56_3eec12e389_16
        value_48 = local_t2p_l53_5fc9cb59f5_2
        value_49 = _Cell(value_48)
        def value_50(capture0):
            def invoke(argument1, argument2):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                return value_50(value_52)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b), (state, capture0,))
        value_53 = value_50(value_49)
        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_53, True)
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_47, "disabled", value_54, value_55, False, True)
        value_57 = local_t2p_l56_3eec12e389_16
        value_58 = local_t2p_l53_5fc9cb59f5_2
        value_59 = _Cell(value_58)
        def value_60(capture0):
            def invoke(argument1, argument2):
                return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_61 = capture0._value if not capture0._state else capture0.get()
                value_62 = _Cell(value_61)
                return value_60(value_62)
            return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_ca_da62a0e08b), (state, capture0,))
        value_63 = value_60(value_59)
        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_resolveDisabled", 1.0, value_63, True)
        value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_57, "_resolveDisabled", value_64, True)
        value_66 = local_t2p_l56_3eec12e389_16
        value_67 = local_t2p_l53_5fc9cb59f5_2
        value_68 = _Cell(value_67)
        def value_69(capture0):
            def invoke(argument1, argument2):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_70 = capture0._value if not capture0._state else capture0.get()
                value_71 = _Cell(value_70)
                return value_69(value_71)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18), (state, capture0,))
        value_72 = value_69(value_68)
        value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "evaluate", 1.0, value_72, True)
        value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_66, "evaluate", value_73, True)
        value_75 = local_t2p_l56_3eec12e389_16
        value_76 = local_t2p_l53_5fc9cb59f5_2
        value_77 = _Cell(value_76)
        def value_78(capture0):
            def invoke(argument1, argument2):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_79 = capture0._value if not capture0._state else capture0.get()
                value_80 = _Cell(value_79)
                return value_78(value_80)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e), (state, capture0,))
        value_81 = value_78(value_77)
        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "_patchContext", 1.0, value_81, True)
        value_83 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_75, "_patchContext", value_82, True)
        value_84 = local_t2p_l56_3eec12e389_16
        value_85 = local_t2p_l53_5fc9cb59f5_2
        value_86 = _Cell(value_85)
        def value_87(capture0):
            def invoke(argument1, argument2):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_88 = capture0._value if not capture0._state else capture0.get()
                value_89 = _Cell(value_88)
                return value_87(value_89)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_2d7ddc599a), (state, capture0,))
        value_90 = value_87(value_86)
        value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "refresh", 0.0, value_90, True)
        value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_84, "refresh", value_91, True)
        value_93 = local_t2p_l56_3eec12e389_16
        value_94 = local_t2p_l53_5fc9cb59f5_2
        value_95 = _Cell(value_94)
        def value_96(capture0):
            def invoke(argument1, argument2):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_97 = capture0._value if not capture0._state else capture0.get()
                value_98 = _Cell(value_97)
                return value_96(value_98)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9), (state, capture0,))
        value_99 = value_96(value_95)
        value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "update", 1.0, value_99, True)
        value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_93, "update", value_100, True)
        value_102 = local_t2p_l56_3eec12e389_16
        value_103 = local_t2p_l53_5fc9cb59f5_2
        value_104 = _Cell(value_103)
        def value_105(capture0):
            def invoke(argument1, argument2):
                return unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_106 = capture0._value if not capture0._state else capture0.get()
                value_107 = _Cell(value_106)
                return value_105(value_107)
            return _Function(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc, invoke, clone, state._function_code(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc), (state, capture0,))
        value_108 = value_105(value_104)
        value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_commitVolatile", 0.0, value_108, True)
        value_110 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_102, "_commitVolatile", value_109, True)
        value_111 = local_t2p_l56_3eec12e389_16
        value_112 = local_t2p_l53_5fc9cb59f5_2
        value_113 = _Cell(value_112)
        def value_114(capture0):
            def invoke(argument1, argument2):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_115 = capture0._value if not capture0._state else capture0.get()
                value_116 = _Cell(value_115)
                return value_114(value_116)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e), (state, capture0,))
        value_117 = value_114(value_113)
        value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "getLocation", 0.0, value_117, True)
        value_119 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_111, "getLocation", value_118, True)
        value_120 = local_t2p_l56_3eec12e389_16
        value_121 = local_t2p_l53_5fc9cb59f5_2
        value_122 = _Cell(value_121)
        def value_123(capture0):
            def invoke(argument1, argument2):
                return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_124 = capture0._value if not capture0._state else capture0.get()
                value_125 = _Cell(value_124)
                return value_123(value_125)
            return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_ca_689df202be), (state, capture0,))
        value_126 = value_123(value_122)
        value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "traceValidation", 1.0, value_126, True)
        value_128 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_120, "traceValidation", value_127, True)
        value_129 = local_t2p_l56_3eec12e389_16
        value_130 = local_t2p_l53_5fc9cb59f5_2
        value_131 = _Cell(value_130)
        def value_132(capture0):
            def invoke(argument1, argument2):
                return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_133 = capture0._value if not capture0._state else capture0.get()
                value_134 = _Cell(value_133)
                return value_132(value_134)
            return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d), (state, capture0,))
        value_135 = value_132(value_131)
        value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_reportImport", 1.0, value_135, True)
        value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_129, "_reportImport", value_136, True)
        value_138 = local_t2p_l56_3eec12e389_16
        value_139 = local_t2p_l53_5fc9cb59f5_2
        value_140 = _Cell(value_139)
        def value_141(capture0):
            def invoke(argument1, argument2):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_142 = capture0._value if not capture0._state else capture0.get()
                value_143 = _Cell(value_142)
                return value_141(value_143)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_dc79d6318f), (state, capture0,))
        value_144 = value_141(value_140)
        value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "init", 0.0, value_144, True)
        value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_138, "init", value_145, True)
        value_147 = local_t2p_l56_3eec12e389_16
        value_148 = local_t2p_l53_5fc9cb59f5_2
        value_149 = _Cell(value_148)
        def value_150(capture0):
            def invoke(argument1, argument2):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_151 = capture0._value if not capture0._state else capture0.get()
                value_152 = _Cell(value_151)
                return value_150(value_152)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b), (state, capture0,))
        value_153 = value_150(value_149)
        value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "_init", 0.0, value_153, True)
        value_155 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_147, "_init", value_154, True)
        value_156 = local_t2p_l53_5fc9cb59f5_2
        value_157 = local_t2p_l55_88de113ff7_13
        value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_157, True)
        value_159 = local_t2p_l55_88de113ff7_13
        local_t2p_l57_b6d032597d_159 = value_159
        value_161 = local_t2p_l55_88de113ff7_13
        value_162 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l58_6c79e4146d_162 = value_162
        value_164 = local_t2p_l58_6c79e4146d_162
        value_165 = "for"
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
        value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_164, value_166, True)
        local_t2p_l59_1390630493_167 = value_167
        value_169 = local_t2p_l58_6c79e4146d_162
        value_170 = local_t2p_l59_1390630493_167
        value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_170, True)
        local_t2p_l60_9f8a8b22eb_171 = value_171
        value_173 = local_t2p_l60_9f8a8b22eb_171
        value_174 = local_t2p_l58_6c79e4146d_162
        value_175 = local_t2p_l59_1390630493_167
        value_176 = "cordis.entry"
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
        value_178 = _Cell(value_177)
        value_179 = _Vector([value_178], 1)
        local_t2p_l61_2f58a2b6a6_179 = _Cell(value_179)
        value_181 = local_t2p_l61_2f58a2b6a6_179
        value_182 = value_181
        value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_173, value_174, value_175, value_182, True)
        value_184 = value_183
        value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_161, "key", value_184, True)
        value_186 = local_t2p_l55_88de113ff7_13
        value_187 = value_186
        value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_187, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2, local_t2p_l239_4a1fc9c484_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee"
    if not _by_value:
        local_t2p_l236_fe30b3e5b5_0 = local_t2p_l236_fe30b3e5b5_0._value if not local_t2p_l236_fe30b3e5b5_0._state else local_t2p_l236_fe30b3e5b5_0.get()
        local_t2p_l237_c486ecb3d7_1 = local_t2p_l237_c486ecb3d7_1._value if not local_t2p_l237_c486ecb3d7_1._state else local_t2p_l237_c486ecb3d7_1.get()
        local_t2p_l238_82cc8a8f4f_2 = local_t2p_l238_82cc8a8f4f_2._value if not local_t2p_l238_82cc8a8f4f_2._state else local_t2p_l238_82cc8a8f4f_2.get()
        local_t2p_l239_4a1fc9c484_3 = local_t2p_l239_4a1fc9c484_3._value if not local_t2p_l239_4a1fc9c484_3._state else local_t2p_l239_4a1fc9c484_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee, unit_a28d0c353178, unit_a3f5c78ce292, unit_cccee44d9889, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee = True
    try:
        value_5 = local_t2p_l239_4a1fc9c484_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l239_4a1fc9c484_3
            value_9 = local_t2p_l236_fe30b3e5b5_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l237_c486ecb3d7_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l238_82cc8a8f4f_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_50d9d15096), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l239_4a1fc9c484_3
            value_26 = local_t2p_l236_fe30b3e5b5_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l237_c486ecb3d7_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l238_82cc8a8f4f_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c(state, local_t2p_l302_10e8864d93_0, local_t2p_l303_3e82642130_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c"
    if not _by_value:
        local_t2p_l303_3e82642130_1 = local_t2p_l303_3e82642130_1._value if not local_t2p_l303_3e82642130_1._state else local_t2p_l303_3e82642130_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c = True
    try:
        value_3 = local_t2p_l303_3e82642130_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc"
    if not _by_value:
        local_t2p_l304_f7bf752b09_0 = local_t2p_l304_f7bf752b09_0._value if not local_t2p_l304_f7bf752b09_0._state else local_t2p_l304_f7bf752b09_0.get()
        local_t2p_l305_b60955803d_1 = local_t2p_l305_b60955803d_1._value if not local_t2p_l305_b60955803d_1._state else local_t2p_l305_b60955803d_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc, unit_a28d0c353178, unit_a3f5c78ce292, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc = True
    try:
        value_3 = local_t2p_l305_b60955803d_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l305_b60955803d_1
            value_7 = local_t2p_l304_f7bf752b09_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_f355f8942c), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l305_b60955803d_1
            value_15 = local_t2p_l304_f7bf752b09_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_7f9cb6d449), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe(state, local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1, local_t2p_l432_a407c87dff_2, local_t2p_l433_9754cc4ce1_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe"
    if not _by_value:
        local_t2p_l430_688a88d892_0 = local_t2p_l430_688a88d892_0._value if not local_t2p_l430_688a88d892_0._state else local_t2p_l430_688a88d892_0.get()
        local_t2p_l431_a3c7a6ae7b_1 = local_t2p_l431_a3c7a6ae7b_1._value if not local_t2p_l431_a3c7a6ae7b_1._state else local_t2p_l431_a3c7a6ae7b_1.get()
        local_t2p_l433_9754cc4ce1_3 = local_t2p_l433_9754cc4ce1_3._value if not local_t2p_l433_9754cc4ce1_3._state else local_t2p_l433_9754cc4ce1_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe, unit_51fda80c043a, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe = True
    try:
        value_5 = local_t2p_l431_a3c7a6ae7b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l433_9754cc4ce1_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l430_688a88d892_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l433_9754cc4ce1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l433_9754cc4ce1_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l433_9754cc4ce1_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_sortKe_bed81b9355(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_564bd19bbe = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_564bd19bbe(state, local_t2p_l503_ed16e6bea3_0, local_t2p_l504_6040cb87d3_1, local_t2p_l505_c54c4e8bce_2, local_t2p_l506_edb8dfdf9f_3, local_t2p_l507_974132fc1e_4, local_t2p_l508_c00033ee7a_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_564bd19bbe"
    if not _by_value:
        local_t2p_l503_ed16e6bea3_0 = local_t2p_l503_ed16e6bea3_0._value if not local_t2p_l503_ed16e6bea3_0._state else local_t2p_l503_ed16e6bea3_0.get()
        local_t2p_l504_6040cb87d3_1 = local_t2p_l504_6040cb87d3_1._value if not local_t2p_l504_6040cb87d3_1._state else local_t2p_l504_6040cb87d3_1.get()
        local_t2p_l508_c00033ee7a_5 = local_t2p_l508_c00033ee7a_5._value if not local_t2p_l508_c00033ee7a_5._state else local_t2p_l508_c00033ee7a_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_564bd19bbe, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_61a42b034eaa, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_564bd19bbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_564bd19bbe = True
    try:
        value_7 = local_t2p_l508_c00033ee7a_5
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_7, True)
        local_t2p_l509_30ff9f5cf5_8 = value_8
        value_10 = local_t2p_l509_30ff9f5cf5_8
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "path", True)
        local_t2p_l510_f728cb540b_11 = value_11
        value_13 = local_t2p_l509_30ff9f5cf5_8
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "ref", True)
        local_t2p_l511_fda375da5f_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "source", False, True)
        local_t2p_l512_06d1e42187_16 = value_16
        value_18 = local_t2p_l512_06d1e42187_16
        value_19 = local_t2p_l510_f728cb540b_11
        local_t2p_l513_e75f8ec5d5_19 = value_19
        value_21 = local_t2p_l513_e75f8ec5d5_19
        value_22 = "reduce"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l514_a1b60fd3d9_24 = value_24
        value_26 = local_t2p_l513_e75f8ec5d5_19
        value_27 = local_t2p_l514_a1b60fd3d9_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l515_5a7553e71f_28 = value_28
        value_30 = local_t2p_l515_5a7553e71f_28
        value_31 = local_t2p_l513_e75f8ec5d5_19
        value_32 = local_t2p_l514_a1b60fd3d9_24
        value_33 = local_t2p_l503_ed16e6bea3_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5), (state, capture0,))
        value_38 = value_35(value_34)
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_38, True)
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l504_6040cb87d3_1
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_40, value_43], 2)
        local_t2p_l516_ae30b01bc5_44 = _Cell(value_44)
        value_46 = local_t2p_l516_ae30b01bc5_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_47, True)
        value_49 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_49, True)
        value_51 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_51, "deepEqual", "deepEqual", True)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = local_t2p_l511_fda375da5f_14
        local_t2p_l517_0d317d136f_54 = value_54
        value_56 = local_t2p_l517_0d317d136f_54
        value_57 = "get"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
        local_t2p_l518_0660c091ee_59 = value_59
        value_61 = local_t2p_l517_0d317d136f_54
        value_62 = local_t2p_l518_0660c091ee_59
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
        local_t2p_l519_8cffd8b1b1_63 = value_63
        value_65 = local_t2p_l519_8cffd8b1b1_63
        value_66 = local_t2p_l517_0d317d136f_54
        value_67 = local_t2p_l518_0660c091ee_59
        value_68 = _Vector([], 0)
        local_t2p_l520_24a0ed1c81_68 = _Cell(value_68)
        value_70 = local_t2p_l520_24a0ed1c81_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_71, True)
        value_73 = value_72
        value_74 = _Cell(value_73)
        value_75 = local_t2p_l512_06d1e42187_16
        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
        local_t2p_l521_fb7dbd9e24_76 = value_76
        value_78 = local_t2p_l521_fb7dbd9e24_76
        value_79 = "get"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_78, value_80, True)
        local_t2p_l522_60f1e343f3_81 = value_81
        value_83 = local_t2p_l521_fb7dbd9e24_76
        value_84 = local_t2p_l522_60f1e343f3_81
        value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_83, value_84, True)
        local_t2p_l523_dc52ff6926_85 = value_85
        value_87 = local_t2p_l523_dc52ff6926_85
        value_88 = local_t2p_l521_fb7dbd9e24_76
        value_89 = local_t2p_l522_60f1e343f3_81
        value_90 = _Vector([], 0)
        local_t2p_l524_fe15ee999e_90 = _Cell(value_90)
        value_92 = local_t2p_l524_fe15ee999e_90
        value_93 = value_92
        value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_87, value_88, value_89, value_93, True)
        value_95 = value_94
        value_96 = _Cell(value_95)
        value_97 = True
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
        value_99 = _Cell(value_98)
        value_100 = _Vector([value_74, value_96, value_99], 3)
        local_t2p_l525_a3d70e171d_100 = _Cell(value_100)
        value_102 = local_t2p_l525_a3d70e171d_100
        value_103 = value_102
        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_103, "deepEqual", True, True)
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104, True)
        if value_105:
            value_106 = _Vector([], 0)
            local_t2p_l526_573d1a5220_106 = _Cell(value_106)
            value_108 = local_t2p_l526_573d1a5220_106
            value_109 = value_108
            value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_109, True)
            return value_110
        else:
            pass
        value_111 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_111 = value_111._value if not value_111._state else value_111.get()
        value_112 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_111, "updateVolatile", "updateVolatile", True)
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_114 = local_t2p_l511_fda375da5f_14
        value_115 = _Cell(value_114)
        value_116 = local_t2p_l512_06d1e42187_16
        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
        value_118 = _Cell(value_117)
        value_119 = _Vector([value_115, value_118], 2)
        local_t2p_l527_e0c5459c24_119 = _Cell(value_119)
        value_121 = local_t2p_l527_e0c5459c24_119
        value_122 = value_121
        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_112, value_113, value_122, "updateVolatile", True, True)
        value_124 = local_t2p_l510_f728cb540b_11
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_125], 1)
        local_t2p_l528_c499f3437c_126 = _Cell(value_126)
        value_128 = local_t2p_l528_c499f3437c_126
        value_129 = value_128
        value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_129, True)
        return value_130
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_131
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_d9247363cf = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_d9247363cf(state, local_t2p_l535_ce7ac7303c_0, local_t2p_l536_9efe786c56_1, local_t2p_l537_b6bbef3564_2, local_t2p_l538_5b7157ca52_3, local_t2p_l539_8d81df9e6d_4, local_t2p_l540_bee0969299_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_d9247363cf"
    if not _by_value:
        local_t2p_l536_9efe786c56_1 = local_t2p_l536_9efe786c56_1._value if not local_t2p_l536_9efe786c56_1._state else local_t2p_l536_9efe786c56_1.get()
        local_t2p_l540_bee0969299_5 = local_t2p_l540_bee0969299_5._value if not local_t2p_l540_bee0969299_5._state else local_t2p_l540_bee0969299_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_d9247363cf, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_d9247363cf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_d9247363cf = True
    try:
        value_7 = local_t2p_l540_bee0969299_5
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "fiber", True)
        value_9 = local_t2p_l536_9efe786c56_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_db6ed06c79 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_db6ed06c79(state, local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_db6ed06c79"
    if not _by_value:
        local_t2p_l547_9596fa1b52_0 = local_t2p_l547_9596fa1b52_0._value if not local_t2p_l547_9596fa1b52_0._state else local_t2p_l547_9596fa1b52_0.get()
        local_t2p_l548_ea772ff224_1 = local_t2p_l548_ea772ff224_1._value if not local_t2p_l548_ea772ff224_1._state else local_t2p_l548_ea772ff224_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_db6ed06c79, unit_28da8ff7f522, unit_4d89f1d7a209, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d7b471c6ca99, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_db6ed06c79:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_e as unit_28da8ff7f522
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_db6ed06c79 = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", False, True)
        local_t2p_l549_ee579b0f4e_3 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "refs", False, True)
        local_t2p_l550_f2642d36b1_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "raw", False, True)
        local_t2p_l551_4aa9d21e64_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "candidate", True, True)
        local_t2p_l552_26016538c9_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "paths", False, True)
        local_t2p_l553_2a47907632_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
        local_t2p_l554_0f472eb6b2_13 = value_13
        value_15 = local_t2p_l549_ee579b0f4e_3
        value_16 = local_t2p_l548_ea772ff224_1
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "fiber", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "ctx", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "fiber", True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_19, True)
        value_21 = local_t2p_l550_f2642d36b1_5
        value_22 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_22, "volatileEntries", "volatileEntries", True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = local_t2p_l549_ee579b0f4e_3
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "effectiveConfig", True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l555_dfdcbc3755_29 = _Cell(value_29)
        value_31 = local_t2p_l555_dfdcbc3755_29
        value_32 = value_31
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_32, "volatileEntries", True, True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_33, True)
        value_35 = local_t2p_l550_f2642d36b1_5
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "length", True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        value_39 = not (value_38)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_43 = True
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
            raise _Return(value_44)
        else:
            pass
        value_45 = local_t2p_l551_4aa9d21e64_7
        value_46 = local_t2p_l548_ea772ff224_1
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "options", True)
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "config", True)
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_48, True)
        value_50 = local_t2p_l552_26016538c9_9
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_51, True)
        value_53 = None
        try:
            try:
                def value_55():
                    nonlocal local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1
                    value_56 = local_t2p_l549_ee579b0f4e_3
                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
                    local_t2p_l556_15b400df29_57 = value_57
                    value_59 = local_t2p_l556_15b400df29_57
                    value_60 = "resolveConfig"
                    value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                    value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_59, value_61, True)
                    local_t2p_l557_e2803761bd_62 = value_62
                    value_64 = local_t2p_l556_15b400df29_57
                    value_65 = local_t2p_l557_e2803761bd_62
                    value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_65, True)
                    local_t2p_l558_a50ee4c0e6_66 = value_66
                    value_68 = local_t2p_l558_a50ee4c0e6_66
                    value_69 = local_t2p_l556_15b400df29_57
                    value_70 = local_t2p_l557_e2803761bd_62
                    value_71 = local_t2p_l551_4aa9d21e64_7
                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
                    value_73 = _Cell(value_72)
                    value_74 = _Vector([value_73], 1)
                    local_t2p_l559_2c535902bc_74 = _Cell(value_74)
                    value_76 = local_t2p_l559_2c535902bc_74
                    value_77 = value_76
                    value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_68, value_69, value_70, value_77, True)
                    value_79 = value_78
                    return value_79
                value_80 = value_55()
                local_t2p_l560_5d6fc149fa_80 = value_80
                value_82 = local_t2p_l552_26016538c9_9
                value_83 = local_t2p_l560_5d6fc149fa_80
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_82, value_83, True)
                value_85 = local_t2p_l560_5d6fc149fa_80
                value_86 = value_85
                value_87 = value_86
            except _Thrown as value_54:
                if value_54.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l561_b018810c9d_87 = _Cell(value_54.value)
                    value_89 = local_t2p_l548_ea772ff224_1
                    value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "ctx", True)
                    value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "logger", True)
                    local_t2p_l562_5ff29ab6b7_91 = value_91
                    value_93 = local_t2p_l562_5ff29ab6b7_91
                    value_94 = "warn"
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                    value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_93, value_95, True)
                    local_t2p_l563_4270d02cdb_96 = value_96
                    value_98 = local_t2p_l562_5ff29ab6b7_91
                    value_99 = local_t2p_l563_4270d02cdb_96
                    value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_98, value_99, True)
                    local_t2p_l564_efa1141083_100 = value_100
                    value_102 = local_t2p_l564_efa1141083_100
                    value_103 = local_t2p_l562_5ff29ab6b7_91
                    value_104 = local_t2p_l563_4270d02cdb_96
                    def value_105():
                        nonlocal local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1
                        value_106 = "volatile config update failed for %C"
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                        value_108 = _Cell(value_107)
                        value_109 = local_t2p_l548_ea772ff224_1
                        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "options", True)
                        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "id", True)
                        value_112 = _Cell(value_111)
                        value_113 = _Vector([value_108, value_112], 2)
                        local_t2p_l565_579a05e406_113 = _Cell(value_113)
                        value_115 = local_t2p_l565_579a05e406_113
                        value_116 = value_115
                        return value_116
                    value_117 = value_105()
                    value_118 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_102, value_103, value_104, value_117, True)
                    value_119 = value_118
                    value_120 = local_t2p_l548_ea772ff224_1
                    value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_120, "ctx", True)
                    value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "logger", True)
                    local_t2p_l566_9f1d9cc683_122 = value_122
                    value_124 = local_t2p_l566_9f1d9cc683_122
                    value_125 = "warn"
                    value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                    value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_124, value_126, True)
                    local_t2p_l567_87123bd059_127 = value_127
                    value_129 = local_t2p_l566_9f1d9cc683_122
                    value_130 = local_t2p_l567_87123bd059_127
                    value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_129, value_130, True)
                    local_t2p_l568_4d938ee070_131 = value_131
                    value_133 = local_t2p_l568_4d938ee070_131
                    value_134 = local_t2p_l566_9f1d9cc683_122
                    value_135 = local_t2p_l567_87123bd059_127
                    def value_136():
                        nonlocal local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1
                        value_137 = local_t2p_l561_b018810c9d_87._value if not local_t2p_l561_b018810c9d_87._state else local_t2p_l561_b018810c9d_87.get()
                        value_138 = _Cell(value_137)
                        value_139 = _Vector([value_138], 1)
                        local_t2p_l569_e4066fede4_139 = _Cell(value_139)
                        value_141 = local_t2p_l569_e4066fede4_139
                        value_142 = value_141
                        return value_142
                    value_143 = value_136()
                    value_144 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_133, value_134, value_135, value_143, True)
                    value_145 = value_144
                    value_146 = True
                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_146,))
                    raise _Return(value_147)
                else:
                    raise
        except BaseException as value_54:
            value_53 = value_54
        if not isinstance(value_53, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_53):
                    pass
            except BaseException as value_54:
                value_53 = value_54
        if value_53 is not None:
            raise value_53
        value_148 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_148 = value_148._value if not value_148._state else value_148.get()
        value_149 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_148, "deepEqual", "deepEqual", True)
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_151 = local_t2p_l549_ee579b0f4e_3
        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "effectiveConfig", True)
        value_154 = _Cell(value_153)
        value_155 = local_t2p_l552_26016538c9_9
        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
        value_157 = _Cell(value_156)
        value_158 = True
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_158,))
        value_160 = _Cell(value_159)
        value_161 = _Vector([value_154, value_157, value_160], 3)
        local_t2p_l570_031a6232cd_161 = _Cell(value_161)
        value_163 = local_t2p_l570_031a6232cd_161
        value_164 = value_163
        value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_149, value_150, value_164, "deepEqual", True, True)
        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_165, True)
        value_167 = not (value_166)
        value_168 = value_167
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_168,))
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_169, True)
        if value_170:
            value_171 = local_t2p_l548_ea772ff224_1
            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, "ctx", True)
            value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "logger", True)
            local_t2p_l571_1d9b267f7c_173 = value_173
            value_175 = local_t2p_l571_1d9b267f7c_173
            value_176 = "debug"
            value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
            value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_175, value_177, True)
            local_t2p_l572_9c6a68fa26_178 = value_178
            value_180 = local_t2p_l571_1d9b267f7c_173
            value_181 = local_t2p_l572_9c6a68fa26_178
            value_182 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_180, value_181, True)
            local_t2p_l573_faea95a5e7_182 = value_182
            value_184 = local_t2p_l573_faea95a5e7_182
            value_185 = local_t2p_l571_1d9b267f7c_173
            value_186 = local_t2p_l572_9c6a68fa26_178
            value_187 = "ordinary config values of %C changed with its volatile values; applying the ordinary update"
            value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
            value_189 = _Cell(value_188)
            value_190 = local_t2p_l548_ea772ff224_1
            value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, "options", True)
            value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_191, "id", True)
            value_193 = _Cell(value_192)
            value_194 = _Vector([value_189, value_193], 2)
            local_t2p_l574_0796ad2be3_194 = _Cell(value_194)
            value_196 = local_t2p_l574_0796ad2be3_194
            value_197 = value_196
            value_198 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_184, value_185, value_186, value_197, True)
            value_199 = value_198
            value_200 = False
            value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_200,))
            raise _Return(value_201)
        else:
            pass
        value_202 = local_t2p_l553_2a47907632_11
        value_203 = local_t2p_l550_f2642d36b1_5
        value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203, True)
        local_t2p_l575_47f4bb310b_204 = value_204
        value_206 = local_t2p_l575_47f4bb310b_204
        value_207 = "flatMap"
        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
        value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_206, value_208, True)
        local_t2p_l576_40d0b7954d_209 = value_209
        value_211 = local_t2p_l575_47f4bb310b_204
        value_212 = local_t2p_l576_40d0b7954d_209
        value_213 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_211, value_212, True)
        local_t2p_l577_ad277bd12b_213 = value_213
        value_215 = local_t2p_l577_ad277bd12b_213
        value_216 = local_t2p_l575_47f4bb310b_204
        value_217 = local_t2p_l576_40d0b7954d_209
        value_218 = local_t2p_l547_9596fa1b52_0
        value_219 = _Cell(value_218)
        value_220 = local_t2p_l552_26016538c9_9
        value_221 = _Cell(value_220)
        def value_222(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_223 = capture0._value if not capture0._state else capture0.get()
                value_224 = _Cell(value_223)
                value_225 = capture1._value if not capture1._state else capture1.get()
                value_226 = _Cell(value_225)
                return value_222(value_224, value_226)
            return _Function(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de, invoke, clone, state._function_code(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de), (state, capture0, capture1,))
        value_227 = value_222(value_219, value_221)
        value_228 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_227, True)
        value_229 = _Cell(value_228)
        value_230 = _Vector([value_229], 1)
        local_t2p_l578_3cf192e1e4_230 = _Cell(value_230)
        value_232 = local_t2p_l578_3cf192e1e4_230
        value_233 = value_232
        value_234 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_215, value_216, value_217, value_233, True)
        value_235 = value_234
        value_236 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_235, True)
        value_237 = local_t2p_l553_2a47907632_11
        value_238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_237, True)
        value_239 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_238, "length", True)
        value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_239, True)
        value_241 = not (value_240)
        value_242 = value_241
        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_242,))
        value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_243, True)
        if value_244:
            value_245 = True
            value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_245,))
            raise _Return(value_246)
        else:
            pass
        value_247 = local_t2p_l554_0f472eb6b2_13
        value_248 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l579_5663c96628_248 = value_248
        value_250 = local_t2p_l579_5663c96628_248
        value_251 = "create"
        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
        value_253 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_250, value_252, True)
        local_t2p_l580_2e3b90f1e5_253 = value_253
        value_255 = local_t2p_l579_5663c96628_248
        value_256 = local_t2p_l580_2e3b90f1e5_253
        value_257 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_255, value_256, True)
        local_t2p_l581_a21ccbd132_257 = value_257
        value_259 = local_t2p_l581_a21ccbd132_257
        value_260 = local_t2p_l579_5663c96628_248
        value_261 = local_t2p_l580_2e3b90f1e5_253
        value_262 = local_t2p_l549_ee579b0f4e_3
        value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262, True)
        value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_263, "ctx", True)
        value_265 = _Cell(value_264)
        value_266 = _Vector([value_265], 1)
        local_t2p_l582_9d7e92cd4c_266 = _Cell(value_266)
        value_268 = local_t2p_l582_9d7e92cd4c_266
        value_269 = value_268
        value_270 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_259, value_260, value_261, value_269, True)
        value_271 = value_270
        value_272 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_247, value_271, True)
        value_273 = local_t2p_l554_0f472eb6b2_13
        value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273, True)
        local_t2p_l583_86a49d153c_274 = value_274
        value_276 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_276 = value_276._value if not value_276._state else value_276.get()
        value_277 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_276, "Context", "Context", True)
        value_278 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_277, "filter", True)
        local_t2p_l584_57f02854f9_278 = value_278
        value_280 = local_t2p_l547_9596fa1b52_0
        value_281 = _Cell(value_280)
        value_282 = local_t2p_l549_ee579b0f4e_3
        value_283 = _Cell(value_282)
        def value_284(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_285 = capture0._value if not capture0._state else capture0.get()
                value_286 = _Cell(value_285)
                value_287 = capture1._value if not capture1._state else capture1.get()
                value_288 = _Cell(value_287)
                return value_284(value_286, value_288)
            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_883b252076), (state, capture0, capture1,))
        value_289 = value_284(value_281, value_283)
        value_290 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_289, True)
        local_t2p_l585_ac66cdd81c_290 = value_290
        value_292 = local_t2p_l583_86a49d153c_274
        value_293 = local_t2p_l584_57f02854f9_278
        value_294 = local_t2p_l585_ac66cdd81c_290
        value_295 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_292, value_293, value_294, True, True)
        value_296 = local_t2p_l585_ac66cdd81c_290
        value_297 = value_296
        value_298 = value_297
        value_299 = None
        try:
            try:
                value_301 = local_t2p_l549_ee579b0f4e_3
                value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301, True)
                value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_302, "ctx", True)
                local_t2p_l586_d888c7611e_303 = value_303
                value_305 = local_t2p_l586_d888c7611e_303
                value_306 = "emit"
                value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                value_308 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_305, value_307, True)
                local_t2p_l587_ef53ba7415_308 = value_308
                value_310 = local_t2p_l586_d888c7611e_303
                value_311 = local_t2p_l587_ef53ba7415_308
                value_312 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_310, value_311, True)
                local_t2p_l588_bc059e6636_312 = value_312
                value_314 = local_t2p_l588_bc059e6636_312
                value_315 = local_t2p_l586_d888c7611e_303
                value_316 = local_t2p_l587_ef53ba7415_308
                value_317 = local_t2p_l554_0f472eb6b2_13
                value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317, True)
                value_319 = _Cell(value_318)
                value_320 = "loader/volatile-update"
                value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
                value_322 = _Cell(value_321)
                value_323 = local_t2p_l553_2a47907632_11
                value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323, True)
                value_325 = _Cell(value_324)
                value_326 = _Vector([value_319, value_322, value_325], 3)
                local_t2p_l589_4a5b73129b_326 = _Cell(value_326)
                value_328 = local_t2p_l589_4a5b73129b_326
                value_329 = value_328
                value_330 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_314, value_315, value_316, value_329, True)
                value_331 = value_330
            except _Thrown as value_300:
                if value_300.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l590_c8a82b8591_331 = _Cell(value_300.value)
                    value_333 = local_t2p_l548_ea772ff224_1
                    value_334 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_333, "ctx", True)
                    value_335 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_334, "logger", True)
                    local_t2p_l591_f4ccb114d8_335 = value_335
                    value_337 = local_t2p_l591_f4ccb114d8_335
                    value_338 = "warn"
                    value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_338,))
                    value_340 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_337, value_339, True)
                    local_t2p_l592_8741627745_340 = value_340
                    value_342 = local_t2p_l591_f4ccb114d8_335
                    value_343 = local_t2p_l592_8741627745_340
                    value_344 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_342, value_343, True)
                    local_t2p_l593_49880a0aff_344 = value_344
                    value_346 = local_t2p_l593_49880a0aff_344
                    value_347 = local_t2p_l591_f4ccb114d8_335
                    value_348 = local_t2p_l592_8741627745_340
                    def value_349():
                        nonlocal local_t2p_l547_9596fa1b52_0, local_t2p_l548_ea772ff224_1
                        value_350 = local_t2p_l590_c8a82b8591_331._value if not local_t2p_l590_c8a82b8591_331._state else local_t2p_l590_c8a82b8591_331.get()
                        value_351 = _Cell(value_350)
                        value_352 = _Vector([value_351], 1)
                        local_t2p_l594_2eb9e74e20_352 = _Cell(value_352)
                        value_354 = local_t2p_l594_2eb9e74e20_352
                        value_355 = value_354
                        return value_355
                    value_356 = value_349()
                    value_357 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_346, value_347, value_348, value_356, True)
                    value_358 = value_357
                else:
                    raise
        except BaseException as value_300:
            value_299 = value_300
        if not isinstance(value_299, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_299):
                    pass
            except BaseException as value_300:
                value_299 = value_300
        if value_299 is not None:
            raise value_299
        value_359 = True
        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_359,))
        raise _Return(value_360)
        value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_361)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79(state, local_t2p_l853_a16b08583d_0, local_t2p_l854_15d1a88b43_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79"
    if not _by_value:
        local_t2p_l853_a16b08583d_0 = local_t2p_l853_a16b08583d_0._value if not local_t2p_l853_a16b08583d_0._state else local_t2p_l853_a16b08583d_0.get()
        local_t2p_l854_15d1a88b43_1 = local_t2p_l854_15d1a88b43_1._value if not local_t2p_l854_15d1a88b43_1._state else local_t2p_l854_15d1a88b43_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79, unit_a28d0c353178, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be1ba0ef79 = True
    try:
        value_3 = local_t2p_l854_15d1a88b43_1
        value_4 = local_t2p_l854_15d1a88b43_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "error_9774", value_5, True)
        value_7 = local_t2p_l854_15d1a88b43_1
        value_8 = local_t2p_l853_a16b08583d_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_0c25ca2772), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476(state, local_t2p_l860_be2c5d7a16_0, local_t2p_l861_4b34706d3a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476"
    if not _by_value:
        local_t2p_l860_be2c5d7a16_0 = local_t2p_l860_be2c5d7a16_0._value if not local_t2p_l860_be2c5d7a16_0._state else local_t2p_l860_be2c5d7a16_0.get()
        local_t2p_l861_4b34706d3a_1 = local_t2p_l861_4b34706d3a_1._value if not local_t2p_l861_4b34706d3a_1._state else local_t2p_l861_4b34706d3a_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476 = True
    try:
        value_3 = local_t2p_l861_4b34706d3a_1
        value_4 = local_t2p_l861_4b34706d3a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l860_be2c5d7a16_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7(state, local_t2p_l868_2819ecb2dc_0, local_t2p_l869_068c6b426f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7"
    if not _by_value:
        local_t2p_l868_2819ecb2dc_0 = local_t2p_l868_2819ecb2dc_0._value if not local_t2p_l868_2819ecb2dc_0._state else local_t2p_l868_2819ecb2dc_0.get()
        local_t2p_l869_068c6b426f_1 = local_t2p_l869_068c6b426f_1._value if not local_t2p_l869_068c6b426f_1._state else local_t2p_l869_068c6b426f_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7, unit_61a42b034eaa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7 = True
    try:
        value_3 = local_t2p_l869_068c6b426f_1
        value_4 = local_t2p_l868_2819ecb2dc_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02 = False
def fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02"
    global _linked_fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_Entry__8c73833f02 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Entry", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
