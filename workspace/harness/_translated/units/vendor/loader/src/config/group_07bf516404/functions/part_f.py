# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e(state) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e, unit_201ee838ff6f, unit_22183e80031a, unit_4851991deb95, unit_4d89f1d7a209, unit_51fda80c043a, unit_55be0e491afa, unit_5f1acd6a945c, unit_5f712ce56f7a, unit_73e301235121, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_8996efbea591, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a08a743a62ea, unit_a3f5c78ce292, unit_a653669a8ed1, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cb71145493b5, unit_d79bc5f7d0bd, unit_de5d9bd8d77f, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_2 as unit_55be0e491afa
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_c as unit_5f712ce56f7a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_9 as unit_a653669a8ed1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_3 as unit_cb71145493b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import async_generator_e0f8d319fe as unit_de5d9bd8d77f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e = True
    try:
        value_1 = state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "EntryGroup", False, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l1_135d58562b_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b, invoke, clone, state._function_code(fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l2_2f5406a576_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "EntryGroup", value_11, value_12, True)
        local_t2p_l3_4724bf89c3_13 = value_13
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = local_t2p_l4_683efe3e44_16
        value_19 = local_t2p_l1_135d58562b_2
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2):
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_ca_c6381ee6ed), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_24, True)
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_18, "context", value_25, value_26, False, True)
        value_28 = local_t2p_l4_683efe3e44_16
        value_29 = local_t2p_l1_135d58562b_2
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke(argument1, argument2):
                return unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82, invoke, clone, state._function_code(unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_73d780cc82), (state, capture0,))
        value_34 = value_31(value_30)
        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "create", 1.0, value_34, True)
        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_28, "create", value_35, True)
        value_37 = local_t2p_l4_683efe3e44_16
        value_38 = local_t2p_l1_135d58562b_2
        value_39 = _Cell(value_38)
        def value_40(capture0):
            def invoke(argument1, argument2):
                return unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                return value_40(value_42)
            return _Function(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad, invoke, clone, state._function_code(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_551b669dad), (state, capture0,))
        value_43 = value_40(value_39)
        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "getOuterStack", 1.0, value_43, True)
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_37, "getOuterStack", value_44, True)
        value_46 = local_t2p_l4_683efe3e44_16
        value_47 = local_t2p_l1_135d58562b_2
        value_48 = _Cell(value_47)
        def value_49(capture0):
            def invoke(argument1, argument2):
                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                return value_49(value_51)
            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d), (state, capture0,))
        value_52 = value_49(value_48)
        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_reject", 2.0, value_52, True)
        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_46, "_reject", value_53, True)
        value_55 = local_t2p_l4_683efe3e44_16
        value_56 = local_t2p_l1_135d58562b_2
        value_57 = _Cell(value_56)
        def value_58(capture0):
            def invoke(argument1, argument2):
                return unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _Cell(value_59)
                return value_58(value_60)
            return _Function(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945, invoke, clone, state._function_code(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945), (state, capture0,))
        value_61 = value_58(value_57)
        value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "unlink", 1.0, value_61, True)
        value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_55, "unlink", value_62, True)
        value_64 = local_t2p_l4_683efe3e44_16
        value_65 = local_t2p_l1_135d58562b_2
        value_66 = _Cell(value_65)
        def value_67(capture0):
            def invoke(argument1, argument2):
                return unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                return value_67(value_69)
            return _Function(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3, invoke, clone, state._function_code(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3), (state, capture0,))
        value_70 = value_67(value_66)
        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "remove", 1.0, value_70, True)
        value_72 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_64, "remove", value_71, True)
        value_73 = local_t2p_l4_683efe3e44_16
        value_74 = local_t2p_l1_135d58562b_2
        value_75 = _Cell(value_74)
        def value_76(capture0):
            def invoke(argument1, argument2):
                return unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_77 = capture0._value if not capture0._state else capture0.get()
                value_78 = _Cell(value_77)
                return value_76(value_78)
            return _Function(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df, invoke, clone, state._function_code(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_7e904717df), (state, capture0,))
        value_79 = value_76(value_75)
        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "update", 1.0, value_79, True)
        value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_73, "update", value_80, True)
        value_82 = local_t2p_l4_683efe3e44_16
        value_83 = local_t2p_l1_135d58562b_2
        value_84 = _Cell(value_83)
        def value_85(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_86 = capture0._value if not capture0._state else capture0.get()
                value_87 = _Cell(value_86)
                return value_85(value_87)
            return _Function(fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc, invoke, clone, state._function_code(fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc), (state, capture0,))
        value_88 = value_85(value_84)
        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "stop", 0.0, value_88, True)
        value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_82, "stop", value_89, True)
        value_91 = local_t2p_l1_135d58562b_2
        value_92 = local_t2p_l3_4724bf89c3_13
        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_92, True)
        value_94 = local_t2p_l3_4724bf89c3_13
        local_t2p_l5_b0cb50bf84_94 = value_94
        value_96 = local_t2p_l3_4724bf89c3_13
        value_97 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l6_67104717c4_97 = value_97
        value_99 = local_t2p_l6_67104717c4_97
        value_100 = "for"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_99, value_101, True)
        local_t2p_l7_cf2c831fd4_102 = value_102
        value_104 = local_t2p_l6_67104717c4_97
        value_105 = local_t2p_l7_cf2c831fd4_102
        value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_104, value_105, True)
        local_t2p_l8_73d7c64049_106 = value_106
        value_108 = local_t2p_l8_73d7c64049_106
        value_109 = local_t2p_l6_67104717c4_97
        value_110 = local_t2p_l7_cf2c831fd4_102
        value_111 = "cordis.group"
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        value_113 = _Cell(value_112)
        value_114 = _Vector([value_113], 1)
        local_t2p_l9_48b1474cb7_114 = _Cell(value_114)
        value_116 = local_t2p_l9_48b1474cb7_114
        value_117 = value_116
        value_118 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_108, value_109, value_110, value_117, True)
        value_119 = value_118
        value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_96, "key", value_119, True)
        value_121 = local_t2p_l3_4724bf89c3_13
        value_122 = value_121
        value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_122, True)
        value_124 = state.global_vendor_loader_src_config_group_ts_Group__5db8eb8afe
        value_124 = value_124._value if not value_124._state else value_124.get()
        value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Group", False, True)
        local_t2p_l10_bfb1783f2d_125 = value_125
        value_127 = state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc
        value_127 = value_127._value if not value_127._state else value_127.get()
        value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_127, "EntryGroup", True)
        local_t2p_l11_3de17e38ad_128 = value_128
        value_130 = local_t2p_l10_bfb1783f2d_125
        value_131 = _Cell(value_130)
        value_132 = local_t2p_l11_3de17e38ad_128
        value_133 = _Cell(value_132)
        def value_134(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_135 = capture0._value if not capture0._state else capture0.get()
                value_136 = _Cell(value_135)
                value_137 = capture1._value if not capture1._state else capture1.get()
                value_138 = _storage._copy_e18b50ad06c684(value_137, True)
                value_139 = _Cell(value_138)
                return value_134(value_136, value_139)
            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_co_a48e33af2e), (state, capture0, capture1,))
        value_140 = value_134(value_131, value_133)
        value_141 = local_t2p_l11_3de17e38ad_128
        value_142 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "Group", value_140, value_141, True)
        local_t2p_l12_ce5cecb714_142 = value_142
        value_144 = local_t2p_l12_ce5cecb714_142
        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "prototype", True)
        local_t2p_l13_7c5e0b83ce_145 = value_145
        value_147 = state.global_vendor_loader_src_config_group_ts_EntryG_883dcd0bdc
        value_147 = value_147._value if not value_147._state else value_147.get()
        value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_147, "EntryGroup", True)
        value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_148, "key", True)
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_149, True)
        local_t2p_l14_1e0578a88a_150 = value_150
        value_152 = local_t2p_l14_1e0578a88a_150
        value_153 = "prototype"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_152, value_154, True)
        if value_155:
            value_156 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Classes may not have a static property named 'prototype'", True)
        else:
            pass
        value_157 = local_t2p_l13_7c5e0b83ce_145
        value_158 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_158 = value_158._value if not value_158._state else value_158.get()
        value_159 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_158, "Service", "Service", True)
        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_159, "init", True)
        value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_160, True)
        value_162 = local_t2p_l10_bfb1783f2d_125
        value_163 = _Cell(value_162)
        def value_164(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_165 = capture0._value if not capture0._state else capture0.get()
                value_166 = _Cell(value_165)
                return value_164(value_166)
            return _Function(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6, invoke, clone, state._function_code(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6), (state, capture0,))
        value_167 = value_164(value_163)
        value_168 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_jsAsyncGenerat_37473d4474(state, "", 0.0, "", value_167, True)
        value_169 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_157, value_161, value_168, "method", True)
        value_170 = local_t2p_l10_bfb1783f2d_125
        value_171 = local_t2p_l12_ce5cecb714_142
        value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_170, value_171, True)
        value_173 = local_t2p_l12_ce5cecb714_142
        local_t2p_l15_c11a0aeb31_173 = value_173
        value_175 = local_t2p_l12_ce5cecb714_142
        value_176 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_176 = _Cell(value_176)
        value_178 = local_t2p_l16_0ee134e0ea_176
        value_179 = value_178
        value_180 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_179, True)
        value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_175, "initial", value_180, True)
        value_182 = local_t2p_l12_ce5cecb714_142
        local_t2p_l17_abcbcd630c_182 = value_182
        value_184 = local_t2p_l12_ce5cecb714_142
        value_185 = local_t2p_l14_1e0578a88a_150
        value_186 = True
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_186,))
        value_188 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_184, value_185, value_187, True)
        value_189 = local_t2p_l12_ce5cecb714_142
        value_190 = value_189
        value_191 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_124, value_190, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3, unit_a08a743a62ea, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3 = True
    try:
        value_3 = local_t2p_l31_c45a39a612_1
        value_4 = local_t2p_l31_c45a39a612_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_1118", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "id", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l31_c45a39a612_1
        value_9 = local_t2p_l30_f4b3324412_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_as_2dd71140b3), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24"
    if not _by_value:
        local_t2p_l54_0591951947_0 = local_t2p_l54_0591951947_0._value if not local_t2p_l54_0591951947_0._state else local_t2p_l54_0591951947_0.get()
        local_t2p_l55_88de113ff7_1 = local_t2p_l55_88de113ff7_1._value if not local_t2p_l55_88de113ff7_1._state else local_t2p_l55_88de113ff7_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24, unit_8996efbea591, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24 = True
    try:
        value_3 = local_t2p_l55_88de113ff7_1
        value_4 = local_t2p_l55_88de113ff7_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "id_1075", value_5, True)
        value_7 = local_t2p_l55_88de113ff7_1
        value_8 = local_t2p_l54_0591951947_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf, invoke, clone, state._function_code(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_08da5fdebf), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae = False
def fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae"
    if not _by_value:
        local_t2p_l163_2b47db7f96_1 = local_t2p_l163_2b47db7f96_1._value if not local_t2p_l163_2b47db7f96_1._state else local_t2p_l163_2b47db7f96_1.get()
        local_t2p_l164_eedf7b2887_2 = local_t2p_l164_eedf7b2887_2._value if not local_t2p_l164_eedf7b2887_2._state else local_t2p_l164_eedf7b2887_2.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "config", False, True)
        local_t2p_l165_e9f40e69ab_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", False, True)
        local_t2p_l166_17780fbaaa_6 = value_6
        value_8 = local_t2p_l165_e9f40e69ab_4
        value_9 = local_t2p_l163_2b47db7f96_1
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "data", True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_10, True)
        value_12 = local_t2p_l166_17780fbaaa_6
        value_13 = local_t2p_l165_e9f40e69ab_4
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        local_t2p_l167_539316a31d_14 = value_14
        value_16 = local_t2p_l167_539316a31d_14
        value_17 = "indexOf"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
        local_t2p_l168_b0cb593167_19 = value_19
        value_21 = local_t2p_l167_539316a31d_14
        value_22 = local_t2p_l168_b0cb593167_19
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
        local_t2p_l169_cfb1510321_23 = value_23
        value_25 = local_t2p_l169_cfb1510321_23
        value_26 = local_t2p_l167_539316a31d_14
        value_27 = local_t2p_l168_b0cb593167_19
        value_28 = local_t2p_l164_eedf7b2887_2
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l170_ee05324780_30 = _Cell(value_30)
        value_32 = local_t2p_l170_ee05324780_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_33, True)
        value_35 = value_34
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_35, True)
        value_37 = local_t2p_l166_17780fbaaa_6
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        value_39 = 0.0
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
        value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_38, value_40, "Ge", True)
        value_42 = value_41
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_45 = local_t2p_l165_e9f40e69ab_4
            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
            local_t2p_l171_a234491217_46 = value_46
            value_48 = local_t2p_l171_a234491217_46
            value_49 = "splice"
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
            value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_50, True)
            local_t2p_l172_329f1406cf_51 = value_51
            value_53 = local_t2p_l171_a234491217_46
            value_54 = local_t2p_l172_329f1406cf_51
            value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_53, value_54, True)
            local_t2p_l173_06567c6827_55 = value_55
            value_57 = local_t2p_l173_06567c6827_55
            value_58 = local_t2p_l171_a234491217_46
            value_59 = local_t2p_l172_329f1406cf_51
            value_60 = local_t2p_l166_17780fbaaa_6
            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
            value_62 = _Cell(value_61)
            value_63 = 1.0
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
            value_65 = _Cell(value_64)
            value_66 = _Vector([value_62, value_65], 2)
            local_t2p_l174_40543aba3e_66 = _Cell(value_66)
            value_68 = local_t2p_l174_40543aba3e_66
            value_69 = value_68
            value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_57, value_58, value_59, value_69, True)
            value_71 = value_70
        else:
            pass
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e = False
def fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e(state, local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e"
    if not _by_value:
        local_t2p_l361_5f6d7b4964_0 = local_t2p_l361_5f6d7b4964_0._value if not local_t2p_l361_5f6d7b4964_0._state else local_t2p_l361_5f6d7b4964_0.get()
        local_t2p_l362_879b73cb89_1 = local_t2p_l362_879b73cb89_1._value if not local_t2p_l362_879b73cb89_1._state else local_t2p_l362_879b73cb89_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e, unit_048cfe28cd6a, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_8 as unit_048cfe28cd6a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_efaffbfe2e = True
    try:
        value_3 = local_t2p_l362_879b73cb89_1
        value_4 = local_t2p_l362_879b73cb89_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "data", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l362_879b73cb89_1
        value_9 = local_t2p_l361_5f6d7b4964_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d, invoke, clone, state._function_code(unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc(state, local_t2p_l385_56d5c46ce1_0, local_t2p_l386_24bcf44e94_1, local_t2p_l387_4172b1a838_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc"
    if not _by_value:
        local_t2p_l385_56d5c46ce1_0 = local_t2p_l385_56d5c46ce1_0._value if not local_t2p_l385_56d5c46ce1_0._state else local_t2p_l385_56d5c46ce1_0.get()
        local_t2p_l386_24bcf44e94_1 = local_t2p_l386_24bcf44e94_1._value if not local_t2p_l386_24bcf44e94_1._state else local_t2p_l386_24bcf44e94_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc, unit_a08a743a62ea
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_4d66f7a3fc = True
    try:
        value_4 = local_t2p_l385_56d5c46ce1_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l386_24bcf44e94_1
        value_7 = unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_me_d32d9b7693(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b = False
def fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b"
    if not _by_value:
        local_t2p_l398_6356d2a8f4_0 = local_t2p_l398_6356d2a8f4_0._value if not local_t2p_l398_6356d2a8f4_0._state else local_t2p_l398_6356d2a8f4_0.get()
        local_t2p_l399_3667e9a70a_1 = local_t2p_l399_3667e9a70a_1._value if not local_t2p_l399_3667e9a70a_1._state else local_t2p_l399_3667e9a70a_1.get()
        local_t2p_l400_502dc902b0_2 = local_t2p_l400_502dc902b0_2._value if not local_t2p_l400_502dc902b0_2._state else local_t2p_l400_502dc902b0_2.get()
        local_t2p_l401_708029a851_3 = local_t2p_l401_708029a851_3._value if not local_t2p_l401_708029a851_3._state else local_t2p_l401_708029a851_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b, unit_51fda80c043a, unit_8996efbea591
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        _linked_fn_vendor_loader_src_config_group_ts_t2p_co_088ff6876b = True
    try:
        value_5 = local_t2p_l398_6356d2a8f4_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l399_3667e9a70a_1
        value_8 = local_t2p_l400_502dc902b0_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l400_502dc902b0_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = local_t2p_l401_708029a851_3
        value_13 = _Cell(value_12)
        value_14 = unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ct_092d3004af(state, value_6, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_EntryG_65048b2380 = False
def fn_vendor_loader_src_config_group_ts_EntryG_65048b2380(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_EntryG_65048b2380"
    global _linked_fn_vendor_loader_src_config_group_ts_EntryG_65048b2380, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_EntryG_65048b2380:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_EntryG_65048b2380 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "EntryGroup", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
