# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c(state) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c, unit_1fbbf905b949, unit_1ff4e8910549, unit_4d89f1d7a209, unit_4e9905632483, unit_51fda80c043a, unit_6cd9b1975144, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d7066306e858, unit_d79bc5f7d0bd, unit_dbe011b8fed4, unit_dde71f1f5d0a, unit_ea9546d6fc02, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b242f1365c = True
    try:
        value_1 = state.global_vendor_loader_src_config_isolate_ts_Real_6cb79bc621
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Realm", False, True)
        local_t2p_l97_710aa6b62f_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l98_fb80d8a83a_4 = value_4
        value_6 = local_t2p_l97_710aa6b62f_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__e3872bfa9d), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l98_fb80d8a83a_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Realm", value_11, value_12, True)
        local_t2p_l99_92f082e013_13 = value_13
        value_15 = local_t2p_l99_92f082e013_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l100_b145b592de_16 = value_16
        value_18 = local_t2p_l100_b145b592de_16
        value_19 = local_t2p_l97_710aa6b62f_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__8670b1b21a), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "access", 1.0, value_24, True)
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_18, "access", value_25, True)
        value_27 = local_t2p_l100_b145b592de_16
        value_28 = local_t2p_l97_710aa6b62f_2
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1, argument2):
                return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__253a210e9e), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "delete", 1.0, value_33, True)
        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_27, "delete", value_34, True)
        value_36 = local_t2p_l100_b145b592de_16
        value_37 = local_t2p_l97_710aa6b62f_2
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _Cell(value_40)
                return value_39(value_41)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__48904a90e4), (state, capture0,))
        value_42 = value_39(value_38)
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_42, True)
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_36, "size", value_43, value_44, False, True)
        value_46 = local_t2p_l97_710aa6b62f_2
        value_47 = local_t2p_l99_92f082e013_13
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_47, True)
        value_49 = local_t2p_l99_92f082e013_13
        value_50 = value_49
        value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_50, True)
        value_52 = state.global_vendor_loader_src_config_isolate_ts_Loca_8b43938347
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "LocalRealm", False, True)
        local_t2p_l101_11840e347f_53 = value_53
        value_55 = state.global_vendor_loader_src_config_isolate_ts_Real_6cb79bc621
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_55, "Realm", True)
        local_t2p_l102_cfdbf1cea5_56 = value_56
        value_58 = local_t2p_l101_11840e347f_53
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l102_cfdbf1cea5_56
        value_61 = _Cell(value_60)
        def value_62(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_63 = capture0._value if not capture0._state else capture0.get()
                value_64 = _Cell(value_63)
                value_65 = capture1._value if not capture1._state else capture1.get()
                value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                value_67 = _Cell(value_66)
                return value_62(value_64, value_67)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47), (state, capture0, capture1,))
        value_68 = value_62(value_59, value_61)
        value_69 = local_t2p_l102_cfdbf1cea5_56
        value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "LocalRealm", value_68, value_69, True)
        local_t2p_l103_c6600a5705_70 = value_70
        value_72 = local_t2p_l103_c6600a5705_70
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "prototype", True)
        local_t2p_l104_7e36effbcb_73 = value_73
        value_75 = local_t2p_l104_7e36effbcb_73
        value_76 = local_t2p_l101_11840e347f_53
        value_77 = _Cell(value_76)
        value_78 = local_t2p_l102_cfdbf1cea5_56
        value_79 = _Cell(value_78)
        def value_80(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_81 = capture0._value if not capture0._state else capture0.get()
                value_82 = _Cell(value_81)
                value_83 = capture1._value if not capture1._state else capture1.get()
                value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                value_85 = _Cell(value_84)
                return value_80(value_82, value_85)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c76590cd4e), (state, capture0, capture1,))
        value_86 = value_80(value_77, value_79)
        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_86, True)
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_75, "suffix", value_87, value_88, False, True)
        value_90 = local_t2p_l101_11840e347f_53
        value_91 = local_t2p_l103_c6600a5705_70
        value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_91, True)
        value_93 = local_t2p_l103_c6600a5705_70
        value_94 = value_93
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_94, True)
        value_96 = state.global_vendor_loader_src_config_isolate_ts_Glob_449e5b0809
        value_96 = value_96._value if not value_96._state else value_96.get()
        value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "GlobalRealm", False, True)
        local_t2p_l105_94afa48e74_97 = value_97
        value_99 = state.global_vendor_loader_src_config_isolate_ts_Real_6cb79bc621
        value_99 = value_99._value if not value_99._state else value_99.get()
        value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_99, "Realm", True)
        local_t2p_l106_ce297db04e_100 = value_100
        value_102 = local_t2p_l105_94afa48e74_97
        value_103 = _Cell(value_102)
        value_104 = local_t2p_l106_ce297db04e_100
        value_105 = _Cell(value_104)
        def value_106(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_107 = capture0._value if not capture0._state else capture0.get()
                value_108 = _Cell(value_107)
                value_109 = capture1._value if not capture1._state else capture1.get()
                value_110 = _storage._copy_e18b50ad06c684(value_109, True)
                value_111 = _Cell(value_110)
                return value_106(value_108, value_111)
            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6), (state, capture0, capture1,))
        value_112 = value_106(value_103, value_105)
        value_113 = local_t2p_l106_ce297db04e_100
        value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "GlobalRealm", value_112, value_113, True)
        local_t2p_l107_4e12ac27c8_114 = value_114
        value_116 = local_t2p_l107_4e12ac27c8_114
        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_116, "prototype", True)
        local_t2p_l108_d9cd7b3475_117 = value_117
        value_119 = local_t2p_l108_d9cd7b3475_117
        value_120 = local_t2p_l105_94afa48e74_97
        value_121 = _Cell(value_120)
        value_122 = local_t2p_l106_ce297db04e_100
        value_123 = _Cell(value_122)
        def value_124(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_125 = capture0._value if not capture0._state else capture0.get()
                value_126 = _Cell(value_125)
                value_127 = capture1._value if not capture1._state else capture1.get()
                value_128 = _storage._copy_e18b50ad06c684(value_127, True)
                value_129 = _Cell(value_128)
                return value_124(value_126, value_129)
            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3), (state, capture0, capture1,))
        value_130 = value_124(value_121, value_123)
        value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_130, True)
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_133 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_119, "suffix", value_131, value_132, False, True)
        value_134 = local_t2p_l105_94afa48e74_97
        value_135 = local_t2p_l107_4e12ac27c8_114
        value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_134, value_135, True)
        value_137 = local_t2p_l107_4e12ac27c8_114
        value_138 = value_137
        value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_138, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__445ed7c152 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__445ed7c152(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, local_t2p_l174_40543aba3e_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__445ed7c152"
    if not _by_value:
        local_t2p_l173_06567c6827_1 = local_t2p_l173_06567c6827_1._value if not local_t2p_l173_06567c6827_1._state else local_t2p_l173_06567c6827_1.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__445ed7c152, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__445ed7c152:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__445ed7c152 = True
    try:
        value_4 = "@"
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = local_t2p_l173_06567c6827_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "label", True)
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_5, value_7, True)
        return value_8
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, local_t2p_l252_8ef0626be3_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1"
    if not _by_value:
        local_t2p_l249_fdaedc4341_0 = local_t2p_l249_fdaedc4341_0._value if not local_t2p_l249_fdaedc4341_0._state else local_t2p_l249_fdaedc4341_0.get()
        local_t2p_l250_56655f14ae_1 = local_t2p_l250_56655f14ae_1._value if not local_t2p_l250_56655f14ae_1._state else local_t2p_l250_56655f14ae_1.get()
        local_t2p_l252_8ef0626be3_3 = local_t2p_l252_8ef0626be3_3._value if not local_t2p_l252_8ef0626be3_3._state else local_t2p_l252_8ef0626be3_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1, unit_51fda80c043a, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1 = True
    try:
        value_5 = local_t2p_l252_8ef0626be3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l249_fdaedc4341_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l250_56655f14ae_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l252_8ef0626be3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__ce1361f36b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea2ae10e2e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ea2ae10e2e(state, local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l315_124c45f2b1_2, local_t2p_l316_152145f1e3_3, local_t2p_l317_421895d534_4, local_t2p_l318_9016ab678c_5, local_t2p_l319_55f9447d0a_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ea2ae10e2e"
    if not _by_value:
        local_t2p_l313_f74b5ddcdd_0 = local_t2p_l313_f74b5ddcdd_0._value if not local_t2p_l313_f74b5ddcdd_0._state else local_t2p_l313_f74b5ddcdd_0.get()
        local_t2p_l314_1c638b37ab_1 = local_t2p_l314_1c638b37ab_1._value if not local_t2p_l314_1c638b37ab_1._state else local_t2p_l314_1c638b37ab_1.get()
        local_t2p_l318_9016ab678c_5 = local_t2p_l318_9016ab678c_5._value if not local_t2p_l318_9016ab678c_5._state else local_t2p_l318_9016ab678c_5.get()
        local_t2p_l319_55f9447d0a_6 = local_t2p_l319_55f9447d0a_6._value if not local_t2p_l319_55f9447d0a_6._state else local_t2p_l319_55f9447d0a_6.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea2ae10e2e, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_73e301235121, unit_8708833b1cd3, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea2ae10e2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea2ae10e2e = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "symbol1", False, True)
        local_t2p_l320_011cf9de93_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "symbol2", False, True)
        local_t2p_l321_fbd27d887b_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "flag1", False, True)
        local_t2p_l322_de35ee4485_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "flag2", False, True)
        local_t2p_l323_ed570822ba_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "symbol3", False, True)
        local_t2p_l324_b4cf9a5979_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "flag3", False, True)
        local_t2p_l325_70cef00322_18 = value_18
        value_20 = local_t2p_l314_1c638b37ab_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = local_t2p_l319_55f9447d0a_6
        value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_21, value_22, True)
        value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_23, True)
        local_t2p_l326_c078a6d1d4_24 = value_24
        value_26 = local_t2p_l320_011cf9de93_8
        local_t2p_l327_e6eb69a503_26 = _Cell(None, False)
        value_28 = None
        try:
            try:
                value_30 = local_t2p_l326_c078a6d1d4_24
                value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_30, 0.0, True)
                local_t2p_l327_e6eb69a503_26._value = value_31
                local_t2p_l327_e6eb69a503_26._state = 0
            except _Thrown as value_29:
                if value_29.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l328_670452ffce_31 = _Cell(value_29.value)
                    value_33 = None
                    try:
                        try:
                            def value_35():
                                nonlocal local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l318_9016ab678c_5, local_t2p_l319_55f9447d0a_6
                                value_36 = None
                                try:
                                    try:
                                        value_38 = local_t2p_l326_c078a6d1d4_24
                                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_38, True)
                                    except _Thrown as value_37:
                                        if value_37.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l329_66e44cccec_39 = _Cell(value_37.value)
                                        else:
                                            raise
                                except BaseException as value_37:
                                    value_36 = value_37
                                if not isinstance(value_36, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_36):
                                            pass
                                    except BaseException as value_37:
                                        value_36 = value_37
                                if value_36 is not None:
                                    raise value_36
                            value_35()
                        except _Thrown as value_34:
                            if value_34.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l330_a7a556d2e6_40 = _Cell(value_34.value)
                            else:
                                raise
                    except BaseException as value_34:
                        value_33 = value_34
                    if not isinstance(value_33, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_33):
                                pass
                        except BaseException as value_34:
                            value_33 = value_34
                    if value_33 is not None:
                        raise value_33
                    value_42 = local_t2p_l328_670452ffce_31._value if not local_t2p_l328_670452ffce_31._state else local_t2p_l328_670452ffce_31.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_42, True)
                else:
                    raise
        except BaseException as value_29:
            value_28 = value_29
        if not isinstance(value_28, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_28):
                    pass
            except BaseException as value_29:
                value_28 = value_29
        if value_28 is not None:
            raise value_28
        value_43 = local_t2p_l327_e6eb69a503_26._value if not local_t2p_l327_e6eb69a503_26._state else local_t2p_l327_e6eb69a503_26.get()
        value_44 = value_43
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_44, True)
        value_46 = local_t2p_l321_fbd27d887b_10
        local_t2p_l331_04a0b96ad3_46 = _Cell(None, False)
        value_48 = None
        try:
            try:
                value_50 = local_t2p_l326_c078a6d1d4_24
                value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_50, 1.0, True)
                local_t2p_l331_04a0b96ad3_46._value = value_51
                local_t2p_l331_04a0b96ad3_46._state = 0
            except _Thrown as value_49:
                if value_49.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l332_2e8e5cea2c_51 = _Cell(value_49.value)
                    value_53 = None
                    try:
                        try:
                            def value_55():
                                nonlocal local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l318_9016ab678c_5, local_t2p_l319_55f9447d0a_6
                                value_56 = None
                                try:
                                    try:
                                        value_58 = local_t2p_l326_c078a6d1d4_24
                                        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_58, True)
                                    except _Thrown as value_57:
                                        if value_57.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l333_c4a0bbdee7_59 = _Cell(value_57.value)
                                        else:
                                            raise
                                except BaseException as value_57:
                                    value_56 = value_57
                                if not isinstance(value_56, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_56):
                                            pass
                                    except BaseException as value_57:
                                        value_56 = value_57
                                if value_56 is not None:
                                    raise value_56
                            value_55()
                        except _Thrown as value_54:
                            if value_54.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l334_b526001ead_60 = _Cell(value_54.value)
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
                    value_62 = local_t2p_l332_2e8e5cea2c_51._value if not local_t2p_l332_2e8e5cea2c_51._state else local_t2p_l332_2e8e5cea2c_51.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_62, True)
                else:
                    raise
        except BaseException as value_49:
            value_48 = value_49
        if not isinstance(value_48, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_48):
                    pass
            except BaseException as value_49:
                value_48 = value_49
        if value_48 is not None:
            raise value_48
        value_63 = local_t2p_l331_04a0b96ad3_46._value if not local_t2p_l331_04a0b96ad3_46._state else local_t2p_l331_04a0b96ad3_46.get()
        value_64 = value_63
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_64, True)
        value_66 = local_t2p_l322_de35ee4485_12
        local_t2p_l335_a902c26e78_66 = _Cell(None, False)
        value_68 = None
        try:
            try:
                value_70 = local_t2p_l326_c078a6d1d4_24
                value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_70, 2.0, True)
                local_t2p_l335_a902c26e78_66._value = value_71
                local_t2p_l335_a902c26e78_66._state = 0
            except _Thrown as value_69:
                if value_69.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l336_38fbb941ca_71 = _Cell(value_69.value)
                    value_73 = None
                    try:
                        try:
                            def value_75():
                                nonlocal local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l318_9016ab678c_5, local_t2p_l319_55f9447d0a_6
                                value_76 = None
                                try:
                                    try:
                                        value_78 = local_t2p_l326_c078a6d1d4_24
                                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_78, True)
                                    except _Thrown as value_77:
                                        if value_77.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l337_e2a8cb9c5b_79 = _Cell(value_77.value)
                                        else:
                                            raise
                                except BaseException as value_77:
                                    value_76 = value_77
                                if not isinstance(value_76, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_76):
                                            pass
                                    except BaseException as value_77:
                                        value_76 = value_77
                                if value_76 is not None:
                                    raise value_76
                            value_75()
                        except _Thrown as value_74:
                            if value_74.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l338_73e917c1d2_80 = _Cell(value_74.value)
                            else:
                                raise
                    except BaseException as value_74:
                        value_73 = value_74
                    if not isinstance(value_73, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_73):
                                pass
                        except BaseException as value_74:
                            value_73 = value_74
                    if value_73 is not None:
                        raise value_73
                    value_82 = local_t2p_l336_38fbb941ca_71._value if not local_t2p_l336_38fbb941ca_71._state else local_t2p_l336_38fbb941ca_71.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_82, True)
                else:
                    raise
        except BaseException as value_69:
            value_68 = value_69
        if not isinstance(value_68, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_68):
                    pass
            except BaseException as value_69:
                value_68 = value_69
        if value_68 is not None:
            raise value_68
        value_83 = local_t2p_l335_a902c26e78_66._value if not local_t2p_l335_a902c26e78_66._state else local_t2p_l335_a902c26e78_66.get()
        value_84 = value_83
        value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_84, True)
        value_86 = local_t2p_l323_ed570822ba_14
        local_t2p_l339_697156627f_86 = _Cell(None, False)
        value_88 = None
        try:
            try:
                value_90 = local_t2p_l326_c078a6d1d4_24
                value_91 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_90, 3.0, True)
                local_t2p_l339_697156627f_86._value = value_91
                local_t2p_l339_697156627f_86._state = 0
            except _Thrown as value_89:
                if value_89.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l340_8671252379_91 = _Cell(value_89.value)
                    value_93 = None
                    try:
                        try:
                            def value_95():
                                nonlocal local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l318_9016ab678c_5, local_t2p_l319_55f9447d0a_6
                                value_96 = None
                                try:
                                    try:
                                        value_98 = local_t2p_l326_c078a6d1d4_24
                                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_98, True)
                                    except _Thrown as value_97:
                                        if value_97.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l341_e05c5baa67_99 = _Cell(value_97.value)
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
                            value_95()
                        except _Thrown as value_94:
                            if value_94.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l342_b343c6b969_100 = _Cell(value_94.value)
                            else:
                                raise
                    except BaseException as value_94:
                        value_93 = value_94
                    if not isinstance(value_93, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_93):
                                pass
                        except BaseException as value_94:
                            value_93 = value_94
                    if value_93 is not None:
                        raise value_93
                    value_102 = local_t2p_l340_8671252379_91._value if not local_t2p_l340_8671252379_91._state else local_t2p_l340_8671252379_91.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_102, True)
                else:
                    raise
        except BaseException as value_89:
            value_88 = value_89
        if not isinstance(value_88, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_88):
                    pass
            except BaseException as value_89:
                value_88 = value_89
        if value_88 is not None:
            raise value_88
        value_103 = local_t2p_l339_697156627f_86._value if not local_t2p_l339_697156627f_86._state else local_t2p_l339_697156627f_86.get()
        value_104 = value_103
        value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_104, True)
        value_106 = local_t2p_l326_c078a6d1d4_24
        value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_106, 4.0, True)
        value_108 = local_t2p_l324_b4cf9a5979_16
        value_109 = local_t2p_l318_9016ab678c_5
        value_110 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_110 = value_110._value if not value_110._state else value_110.get()
        value_111 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_110, "Context", "Context", True)
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, "isolate", True)
        value_113 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_109, value_112, True)
        value_114 = local_t2p_l319_55f9447d0a_6
        value_115 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_113, value_114, True)
        value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_108, value_115, True)
        value_117 = local_t2p_l325_70cef00322_18
        value_118 = local_t2p_l318_9016ab678c_5
        value_119 = local_t2p_l313_f74b5ddcdd_0
        value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119, True)
        value_121 = local_t2p_l319_55f9447d0a_6
        value_122 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_120, value_121, True)
        value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_118, value_122, True)
        value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_117, value_123, True)
        value_125 = local_t2p_l320_011cf9de93_8
        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125, True)
        value_127 = local_t2p_l324_b4cf9a5979_16
        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
        value_129 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_126, value_128, True)
        value_130 = value_129
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
        local_t2p_l343_a5205c3b57_131 = value_131
        value_133 = local_t2p_l343_a5205c3b57_131
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_133, True)
        if value_134:
            value_136 = local_t2p_l343_a5205c3b57_131
            value_135 = value_136
        else:
            value_137 = local_t2p_l321_fbd27d887b_10
            value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137, True)
            value_139 = local_t2p_l324_b4cf9a5979_16
            value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
            value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_138, value_140, True)
            value_142 = value_141
            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
            value_135 = value_143
        value_144 = value_135
        local_t2p_l344_14dfc5db96_144 = value_144
        value_146 = local_t2p_l344_14dfc5db96_144
        value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_146, True)
        if value_147:
            value_149 = local_t2p_l322_de35ee4485_12
            value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
            value_151 = local_t2p_l325_70cef00322_18
            value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
            value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_150, value_152, True)
            value_154 = value_153
            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
            value_156 = local_t2p_l322_de35ee4485_12
            value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156, True)
            value_158 = local_t2p_l323_ed570822ba_14
            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
            value_160 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_157, value_159, True)
            value_161 = value_160
            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_161,))
            value_163 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_155, value_162, True)
            value_164 = not (value_163)
            value_165 = value_164
            value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_165,))
            value_148 = value_166
        else:
            value_167 = local_t2p_l344_14dfc5db96_144
            value_148 = value_167
        value_168 = value_148
        raise _Return(value_168)
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_169)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l437_889804e607_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3"
    if not _by_value:
        local_t2p_l434_82ee72bd7a_0 = local_t2p_l434_82ee72bd7a_0._value if not local_t2p_l434_82ee72bd7a_0._state else local_t2p_l434_82ee72bd7a_0.get()
        local_t2p_l435_db9aa165d2_1 = local_t2p_l435_db9aa165d2_1._value if not local_t2p_l435_db9aa165d2_1._state else local_t2p_l435_db9aa165d2_1.get()
        local_t2p_l436_f9299e6a57_2 = local_t2p_l436_f9299e6a57_2._value if not local_t2p_l436_f9299e6a57_2._state else local_t2p_l436_f9299e6a57_2.get()
        local_t2p_l437_889804e607_3 = local_t2p_l437_889804e607_3._value if not local_t2p_l437_889804e607_3._state else local_t2p_l437_889804e607_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3, unit_4e9905632483, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3 = True
    try:
        value_5 = local_t2p_l437_889804e607_3
        value_6 = local_t2p_l437_889804e607_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:4516:4548:arrayPattern", True)
        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_7, 0.0, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8, True)
        value_10 = local_t2p_l437_889804e607_3
        value_11 = local_t2p_l434_82ee72bd7a_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l435_db9aa165d2_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l436_f9299e6a57_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__b8b291e058), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749(state, local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, local_t2p_l441_8510a59661_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749"
    if not _by_value:
        local_t2p_l438_aa2616c465_0 = local_t2p_l438_aa2616c465_0._value if not local_t2p_l438_aa2616c465_0._state else local_t2p_l438_aa2616c465_0.get()
        local_t2p_l439_3c123da189_1 = local_t2p_l439_3c123da189_1._value if not local_t2p_l439_3c123da189_1._state else local_t2p_l439_3c123da189_1.get()
        local_t2p_l440_8d797c0d3a_2 = local_t2p_l440_8d797c0d3a_2._value if not local_t2p_l440_8d797c0d3a_2._state else local_t2p_l440_8d797c0d3a_2.get()
        local_t2p_l441_8510a59661_3 = local_t2p_l441_8510a59661_3._value if not local_t2p_l441_8510a59661_3._state else local_t2p_l441_8510a59661_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749, unit_73e301235121, unit_a28d0c353178, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749 = True
    try:
        value_5 = local_t2p_l441_8510a59661_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:4516:4548:arrayPattern", True)
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_6, 4.0, True)
        value_8 = local_t2p_l441_8510a59661_3
        value_9 = local_t2p_l438_aa2616c465_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l439_3c123da189_1
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l440_8d797c0d3a_2
        value_14 = _Cell(value_13)
        def value_15(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_15(value_18, value_20, value_22)
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__0cb542a538), (state, capture0, capture1, capture2,))
        value_23 = value_15(value_10, value_12, value_14)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_8, value_23, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5(state, local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5"
    if not _by_value:
        local_t2p_l534_4bfc2a95c8_0 = local_t2p_l534_4bfc2a95c8_0._value if not local_t2p_l534_4bfc2a95c8_0._state else local_t2p_l534_4bfc2a95c8_0.get()
        local_t2p_l535_ce7ac7303c_1 = local_t2p_l535_ce7ac7303c_1._value if not local_t2p_l535_ce7ac7303c_1._state else local_t2p_l535_ce7ac7303c_1.get()
        local_t2p_l536_9efe786c56_2 = local_t2p_l536_9efe786c56_2._value if not local_t2p_l536_9efe786c56_2._state else local_t2p_l536_9efe786c56_2.get()
        local_t2p_l537_b6bbef3564_3 = local_t2p_l537_b6bbef3564_3._value if not local_t2p_l537_b6bbef3564_3._state else local_t2p_l537_b6bbef3564_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5, unit_a28d0c353178, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5 = True
    try:
        value_5 = local_t2p_l537_b6bbef3564_3
        value_6 = local_t2p_l534_4bfc2a95c8_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l535_ce7ac7303c_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l536_9efe786c56_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_5, value_20, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d = False
def fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d(state, local_t2p_l583_86a49d153c_0, local_t2p_l584_57f02854f9_1, local_t2p_l585_ac66cdd81c_2, local_t2p_l586_d888c7611e_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d"
    if not _by_value:
        local_t2p_l583_86a49d153c_0 = local_t2p_l583_86a49d153c_0._value if not local_t2p_l583_86a49d153c_0._state else local_t2p_l583_86a49d153c_0.get()
        local_t2p_l584_57f02854f9_1 = local_t2p_l584_57f02854f9_1._value if not local_t2p_l584_57f02854f9_1._state else local_t2p_l584_57f02854f9_1.get()
        local_t2p_l585_ac66cdd81c_2 = local_t2p_l585_ac66cdd81c_2._value if not local_t2p_l585_ac66cdd81c_2._state else local_t2p_l585_ac66cdd81c_2.get()
        local_t2p_l586_d888c7611e_3 = local_t2p_l586_d888c7611e_3._value if not local_t2p_l586_d888c7611e_3._state else local_t2p_l586_d888c7611e_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d, unit_0855831083a6, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d = True
    try:
        value_5 = local_t2p_l586_d888c7611e_3
        value_6 = local_t2p_l586_d888c7611e_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "symbol_3589", True)
        local_t2p_l587_ef53ba7415_7 = value_7
        value_9 = local_t2p_l587_ef53ba7415_7
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_12 = local_t2p_l586_d888c7611e_3
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, "entry_2917", True)
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "ctx", True)
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "reflect", True)
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "store", True)
            value_17 = local_t2p_l586_d888c7611e_3
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, "symbol_3589", True)
            value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_16, value_18, True)
            value_11 = value_19
        else:
            value_20 = local_t2p_l587_ef53ba7415_7
            value_11 = value_20
        value_21 = value_11
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_21, True)
        value_23 = local_t2p_l586_d888c7611e_3
        value_24 = local_t2p_l583_86a49d153c_0
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l584_57f02854f9_1
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l585_ac66cdd81c_2
        value_29 = _Cell(value_28)
        def value_30(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                value_34 = capture1._value if not capture1._state else capture1.get()
                value_35 = _Cell(value_34)
                value_36 = capture2._value if not capture2._state else capture2.get()
                value_37 = _Cell(value_36)
                return value_30(value_33, value_35, value_37)
            return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__9a2e5cfa5e), (state, capture0, capture1, capture2,))
        value_38 = value_30(value_25, value_27, value_29)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223(state, local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223"
    if not _by_value:
        local_t2p_l703_80f3c30de0_0 = local_t2p_l703_80f3c30de0_0._value if not local_t2p_l703_80f3c30de0_0._state else local_t2p_l703_80f3c30de0_0.get()
        local_t2p_l704_98633b8250_1 = local_t2p_l704_98633b8250_1._value if not local_t2p_l704_98633b8250_1._state else local_t2p_l704_98633b8250_1.get()
        local_t2p_l705_e7f5534963_2 = local_t2p_l705_e7f5534963_2._value if not local_t2p_l705_e7f5534963_2._state else local_t2p_l705_e7f5534963_2.get()
        local_t2p_l706_09657225a7_3 = local_t2p_l706_09657225a7_3._value if not local_t2p_l706_09657225a7_3._state else local_t2p_l706_09657225a7_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223 = True
    try:
        value_5 = local_t2p_l706_09657225a7_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "newMap_2985", True)
        local_t2p_l707_808941561b_6 = value_6
        value_8 = local_t2p_l706_09657225a7_3
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "name_3072", True)
        local_t2p_l708_5e30f2c0b4_9 = value_9
        value_11 = local_t2p_l705_e7f5534963_2
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l706_09657225a7_3
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, "entry_2917", True)
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l706_09657225a7_3
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, "name_3072", True)
        value_19 = _Cell(value_18)
        value_20 = True
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_16, value_19, value_22], 3)
        local_t2p_l709_b1faa52625_23 = _Cell(value_23)
        value_25 = local_t2p_l709_b1faa52625_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_26, "access", True, True)
        local_t2p_l710_4392852b6a_27 = value_27
        value_29 = local_t2p_l707_808941561b_6
        value_30 = local_t2p_l708_5e30f2c0b4_9
        value_31 = local_t2p_l710_4392852b6a_27
        value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_29, value_30, value_31, True, True)
        value_33 = local_t2p_l710_4392852b6a_27
        value_34 = value_33
        value_35 = value_34
        value_36 = local_t2p_l706_09657225a7_3
        value_37 = local_t2p_l703_80f3c30de0_0
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l704_98633b8250_1
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l705_e7f5534963_2
        value_42 = _Cell(value_41)
        def value_43(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                return value_43(value_46, value_48, value_50)
            return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3), (state, capture0, capture1, capture2,))
        value_51 = value_43(value_38, value_40, value_42)
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_51, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f = False
def fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f(state, local_t2p_l711_e6ca9a797e_0, local_t2p_l712_bf83713cf2_1, local_t2p_l713_5ca124dbfe_2, local_t2p_l714_8cfc59fefb_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f"
    if not _by_value:
        local_t2p_l711_e6ca9a797e_0 = local_t2p_l711_e6ca9a797e_0._value if not local_t2p_l711_e6ca9a797e_0._state else local_t2p_l711_e6ca9a797e_0.get()
        local_t2p_l712_bf83713cf2_1 = local_t2p_l712_bf83713cf2_1._value if not local_t2p_l712_bf83713cf2_1._state else local_t2p_l712_bf83713cf2_1.get()
        local_t2p_l713_5ca124dbfe_2 = local_t2p_l713_5ca124dbfe_2._value if not local_t2p_l713_5ca124dbfe_2._state else local_t2p_l713_5ca124dbfe_2.get()
        local_t2p_l714_8cfc59fefb_3 = local_t2p_l714_8cfc59fefb_3._value if not local_t2p_l714_8cfc59fefb_3._state else local_t2p_l714_8cfc59fefb_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f0337c882f = True
    try:
        value_5 = local_t2p_l714_8cfc59fefb_3
        value_6 = local_t2p_l711_e6ca9a797e_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l712_bf83713cf2_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l713_5ca124dbfe_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__3eafbc6223), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9(state, local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1, local_t2p_l721_7cc20d5e03_2, local_t2p_l722_eadf510c11_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9"
    if not _by_value:
        local_t2p_l719_923b901014_0 = local_t2p_l719_923b901014_0._value if not local_t2p_l719_923b901014_0._state else local_t2p_l719_923b901014_0.get()
        local_t2p_l720_5eb1284116_1 = local_t2p_l720_5eb1284116_1._value if not local_t2p_l720_5eb1284116_1._state else local_t2p_l720_5eb1284116_1.get()
        local_t2p_l721_7cc20d5e03_2 = local_t2p_l721_7cc20d5e03_2._value if not local_t2p_l721_7cc20d5e03_2._state else local_t2p_l721_7cc20d5e03_2.get()
        local_t2p_l722_eadf510c11_3 = local_t2p_l722_eadf510c11_3._value if not local_t2p_l722_eadf510c11_3._state else local_t2p_l722_eadf510c11_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9, unit_1ff4e8910549, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9e2d0bb3a9 = True
    try:
        value_5 = local_t2p_l722_eadf510c11_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "name_3072", "name", False, True)
        value_7 = local_t2p_l722_eadf510c11_3
        value_8 = local_t2p_l719_923b901014_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l720_5eb1284116_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l721_7cc20d5e03_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__9bc0312bc5), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49(state, local_t2p_l766_b9767ceb6a_0, local_t2p_l767_4e0b331f2b_1, local_t2p_l768_78a200b398_2, local_t2p_l769_9461ad846f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49"
    if not _by_value:
        local_t2p_l766_b9767ceb6a_0 = local_t2p_l766_b9767ceb6a_0._value if not local_t2p_l766_b9767ceb6a_0._state else local_t2p_l766_b9767ceb6a_0.get()
        local_t2p_l767_4e0b331f2b_1 = local_t2p_l767_4e0b331f2b_1._value if not local_t2p_l767_4e0b331f2b_1._state else local_t2p_l767_4e0b331f2b_1.get()
        local_t2p_l768_78a200b398_2 = local_t2p_l768_78a200b398_2._value if not local_t2p_l768_78a200b398_2._state else local_t2p_l768_78a200b398_2.get()
        local_t2p_l769_9461ad846f_3 = local_t2p_l769_9461ad846f_3._value if not local_t2p_l769_9461ad846f_3._state else local_t2p_l769_9461ad846f_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49, unit_a28d0c353178, unit_dbe011b8fed4
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49 = True
    try:
        value_5 = local_t2p_l769_9461ad846f_3
        value_6 = local_t2p_l769_9461ad846f_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:2924:2928:parameterInput", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_7, True)
        value_9 = local_t2p_l769_9461ad846f_3
        value_10 = local_t2p_l766_b9767ceb6a_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l767_4e0b331f2b_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l768_78a200b398_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a = False
def fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a(state, local_t2p_l835_11a38ffe53_0, local_t2p_l836_70b0063153_1, local_t2p_l837_b176fe1916_2, local_t2p_l838_d87e7a1018_3, local_t2p_l839_a396722b54_4, local_t2p_l840_306f836722_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a"
    if not _by_value:
        local_t2p_l835_11a38ffe53_0 = local_t2p_l835_11a38ffe53_0._value if not local_t2p_l835_11a38ffe53_0._state else local_t2p_l835_11a38ffe53_0.get()
        local_t2p_l836_70b0063153_1 = local_t2p_l836_70b0063153_1._value if not local_t2p_l836_70b0063153_1._state else local_t2p_l836_70b0063153_1.get()
        local_t2p_l837_b176fe1916_2 = local_t2p_l837_b176fe1916_2._value if not local_t2p_l837_b176fe1916_2._state else local_t2p_l837_b176fe1916_2.get()
        local_t2p_l838_d87e7a1018_3 = local_t2p_l838_d87e7a1018_3._value if not local_t2p_l838_d87e7a1018_3._state else local_t2p_l838_d87e7a1018_3.get()
        local_t2p_l840_306f836722_5 = local_t2p_l840_306f836722_5._value if not local_t2p_l840_306f836722_5._state else local_t2p_l840_306f836722_5.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a, unit_1fbbf905b949, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a = True
    try:
        value_7 = local_t2p_l835_11a38ffe53_0
        value_8 = local_t2p_l836_70b0063153_1
        value_9 = local_t2p_l840_306f836722_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l837_b176fe1916_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l838_d87e7a1018_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l840_306f836722_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l840_306f836722_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l840_306f836722_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__69f2c35de6(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9:
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_isolate_ts_Real_6cb79bc621
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
