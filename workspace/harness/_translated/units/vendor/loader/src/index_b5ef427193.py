# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf = False
def fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf(state) -> None:
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf, unit_02e8c38ac988, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf = True
    try:
        value_1 = state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Loader", False, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "EntryTree", "EntryTree", True)
        local_t2p_l2_2f5406a576_5 = value_5
        value_7 = local_t2p_l1_135d58562b_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2_2f5406a576_5
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_11(value_13, value_16)
            return _Function(fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        value_18 = local_t2p_l2_2f5406a576_5
        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "Loader", value_17, value_18, True)
        local_t2p_l3_4724bf89c3_19 = value_19
        value_21 = local_t2p_l3_4724bf89c3_19
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "prototype", True)
        local_t2p_l4_683efe3e44_22 = value_22
        value_24 = local_t2p_l4_683efe3e44_22
        value_25 = local_t2p_l1_135d58562b_2
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l2_2f5406a576_5
        value_28 = _Cell(value_27)
        def value_29(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                value_32 = capture1._value if not capture1._state else capture1.get()
                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                value_34 = _Cell(value_33)
                return value_29(value_31, value_34)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8), (state, capture0, capture1,))
        value_35 = value_29(value_26, value_28)
        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "commit", 1.0, value_35, True)
        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_24, "commit", value_36, True)
        value_38 = local_t2p_l4_683efe3e44_22
        value_39 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_39, "Service", "Service", True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "check", True)
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_41, True)
        value_43 = local_t2p_l1_135d58562b_2
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l2_2f5406a576_5
        value_46 = _Cell(value_45)
        def value_47(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_vendor_loader_src_index_ts_t2p_call_7496_cda93cfbc2(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_48 = capture0._value if not capture0._state else capture0.get()
                value_49 = _Cell(value_48)
                value_50 = capture1._value if not capture1._state else capture1.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                return value_47(value_49, value_52)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_7496_cda93cfbc2, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_7496_cda93cfbc2), (state, capture0, capture1,))
        value_53 = value_47(value_44, value_46)
        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 0.0, value_53, True)
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_38, value_42, value_54, "method", True)
        value_56 = local_t2p_l4_683efe3e44_22
        value_57 = local_t2p_l1_135d58562b_2
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l2_2f5406a576_5
        value_60 = _Cell(value_59)
        def value_61(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _Cell(value_62)
                value_64 = capture1._value if not capture1._state else capture1.get()
                value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                value_66 = _Cell(value_65)
                return value_61(value_63, value_66)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f), (state, capture0, capture1,))
        value_67 = value_61(value_58, value_60)
        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "showLog", 2.0, value_67, True)
        value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_56, "showLog", value_68, True)
        value_70 = local_t2p_l4_683efe3e44_22
        value_71 = local_t2p_l1_135d58562b_2
        value_72 = _Cell(value_71)
        value_73 = local_t2p_l2_2f5406a576_5
        value_74 = _Cell(value_73)
        def value_75(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_76 = capture0._value if not capture0._state else capture0.get()
                value_77 = _Cell(value_76)
                value_78 = capture1._value if not capture1._state else capture1.get()
                value_79 = _storage._copy_e18b50ad06c684(value_78, True)
                value_80 = _Cell(value_79)
                return value_75(value_77, value_80)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6), (state, capture0, capture1,))
        value_81 = value_75(value_72, value_74)
        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "locate", 0.0, value_81, True)
        value_83 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_70, "locate", value_82, True)
        value_84 = local_t2p_l4_683efe3e44_22
        value_85 = local_t2p_l1_135d58562b_2
        value_86 = _Cell(value_85)
        value_87 = local_t2p_l2_2f5406a576_5
        value_88 = _Cell(value_87)
        def value_89(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_vendor_loader_src_index_ts_t2p_call_8237_3562cf2e88(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_90 = capture0._value if not capture0._state else capture0.get()
                value_91 = _Cell(value_90)
                value_92 = capture1._value if not capture1._state else capture1.get()
                value_93 = _storage._copy_e18b50ad06c684(value_92, True)
                value_94 = _Cell(value_93)
                return value_89(value_91, value_94)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_8237_3562cf2e88, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_8237_3562cf2e88), (state, capture0, capture1,))
        value_95 = value_89(value_86, value_88)
        value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "exit", 0.0, value_95, True)
        value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_84, "exit", value_96, True)
        value_98 = local_t2p_l4_683efe3e44_22
        value_99 = local_t2p_l1_135d58562b_2
        value_100 = _Cell(value_99)
        value_101 = local_t2p_l2_2f5406a576_5
        value_102 = _Cell(value_101)
        def value_103(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_104 = capture0._value if not capture0._state else capture0.get()
                value_105 = _Cell(value_104)
                value_106 = capture1._value if not capture1._state else capture1.get()
                value_107 = _storage._copy_e18b50ad06c684(value_106, True)
                value_108 = _Cell(value_107)
                return value_103(value_105, value_108)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5), (state, capture0, capture1,))
        value_109 = value_103(value_100, value_102)
        value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "unwrapExports", 1.0, value_109, True)
        value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_98, "unwrapExports", value_110, True)
        value_112 = local_t2p_l1_135d58562b_2
        value_113 = local_t2p_l3_4724bf89c3_19
        value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_113, True)
        value_115 = local_t2p_l3_4724bf89c3_19
        value_116 = value_115
        value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_116, True)
        value_118 = state.global_vendor_loader_src_index_ts_t2p_default_e_dda9349721
        value_118 = value_118._value if not value_118._state else value_118.get()
        value_119 = state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d
        value_119 = value_119._value if not value_119._state else value_119.get()
        value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_119, "Loader", True)
        value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_120, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869 = False
def fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869, unit_02e8c38ac988, unit_4851991deb95, unit_5eff9a3dc39c, unit_6cd9b1975144, unit_74c57addc6ff, unit_8708833b1cd3, unit_98de00645690, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from harness._translated.units.vendor.loader.src import internal_8c65d5718f as unit_98de00645690
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869 = True
    try:
        value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = _Cell(value_13)
        value_15 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = _Cell(value_15)
        value_17 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = _Cell(value_17)
        value_19 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = _Cell(value_19)
        value_21 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = _Cell(value_21)
        value_23 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = _Cell(value_23)
        value_25 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = _Cell(value_25)
        value_27 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28], 14)
        local_t2p_l5_b0cb50bf84_29 = _Cell(value_29)
        value_31 = local_t2p_l5_b0cb50bf84_29
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d = False
def fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d(state) -> None:
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_module_ev_08defcbc8d = True
    try:
        value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387 = False
def fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387 = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c(state)
            def clone():
                return value_5()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de(state)
            def clone():
                return value_9()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb(state)
            def clone():
                return value_13()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d(state)
            def clone():
                return value_21()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_25 = value_25._value if not value_25._state else value_25.get()
        def value_26():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603(state)
            def clone():
                return value_26()
            return _Function(fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603), (state, ))
        value_27 = value_26()
        value_28 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Loader", value_25, "Loader_2737", value_27, True)
        value_29 = _Cell(value_28)
        value_30 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_30 = value_30._value if not value_30._state else value_30.get()
        def value_31():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd(state)
            def clone():
                return value_31()
            return _Function(fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd), (state, ))
        value_32 = value_31()
        value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "default", value_30, "t2p_default_export_value", value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_29, value_34], 8)
        local_t2p_l6_67104717c4_35 = _Cell(value_35)
        value_37 = local_t2p_l6_67104717c4_35
        return value_37
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca = False
def fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Context", "@deepseek-ai/cordis", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state)
            def clone():
                return value_5()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Inject", "@deepseek-ai/cordis", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state)
            def clone():
                return value_9()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Service", "@deepseek-ai/cordis", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state)
            def clone():
                return value_13()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ValidationError", "@deepseek-ai/cordis", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "defineProperty", "@deepseek-ai/cosmokit", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7(state)
            def clone():
                return value_21()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "@deepseek-ai/cosmokit", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d(state)
            def clone():
                return value_25()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ModuleLoader", "./internal.ts", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d(state)
            def clone():
                return value_29()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Entry", "./config/entry.ts", value_30, True)
        value_32 = _Cell(value_31)
        def value_33():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c(state)
            def clone():
                return value_33()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "EntryGroup", "./config/group.ts", value_34, True)
        value_36 = _Cell(value_35)
        def value_37():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de(state)
            def clone():
                return value_37()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "default", "./config/isolate.ts", value_38, True)
        value_40 = _Cell(value_39)
        def value_41():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb(state)
            def clone():
                return value_41()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb), (state, ))
        value_42 = value_41()
        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "EntryTree", "./config/tree.ts", value_42, True)
        value_44 = _Cell(value_43)
        def value_45():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a(state)
            def clone():
                return value_45()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a), (state, ))
        value_46 = value_45()
        value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "interpolate", "./config/utils.ts", value_46, True)
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32, value_36, value_40, value_44, value_48], 12)
        local_t2p_l7_cf2c831fd4_49 = _Cell(value_49)
        value_51 = local_t2p_l7_cf2c831fd4_49
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e = False
def fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_9cba15422e = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7 = False
def fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b96b8e64b7 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d = False
def fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d, unit_98de00645690
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d:
        from harness._translated.units.vendor.loader.src import internal_8c65d5718f as unit_98de00645690
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_b2f9e5ed5d = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d = False
def fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d, unit_74c57addc6ff
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d:
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_596d0a0a9d = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c = False
def fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c, unit_4851991deb95
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_0f10ab574c = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de = False
def fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de:
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e816ca27de = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb = False
def fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_048ddf0fcb = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a = False
def fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_acbe9f5c9a = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_method_73_6f8ad6c3bc = False
def fn_vendor_loader_src_index_ts_t2p_method_73_6f8ad6c3bc(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_73_6f8ad6c3bc"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_73_6f8ad6c3bc, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_73_6f8ad6c3bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_method_73_6f8ad6c3bc = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8 = False
def fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
        local_t2p_l14_1e0578a88a_2 = local_t2p_l14_1e0578a88a_2._value if not local_t2p_l14_1e0578a88a_2._state else local_t2p_l14_1e0578a88a_2.get()
        local_t2p_l15_c11a0aeb31_3 = local_t2p_l15_c11a0aeb31_3._value if not local_t2p_l15_c11a0aeb31_3._state else local_t2p_l15_c11a0aeb31_3.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_7398_11e64f8cc8 = True
    try:
        value_5 = local_t2p_l12_ce5cecb714_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l14_1e0578a88a_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l13_7c5e0b83ce_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l15_c11a0aeb31_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = fn_vendor_loader_src_index_ts_t2p_method_73_6f8ad6c3bc(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_method_74_b656d73747 = False
def fn_vendor_loader_src_index_ts_t2p_method_74_b656d73747(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_74_b656d73747"
    if not _by_value:
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_74_b656d73747, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_74_b656d73747:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_method_74_b656d73747 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "config", False, True)
        local_t2p_l19_4c1a73dcb3_4 = value_4
        value_6 = local_t2p_l19_4c1a73dcb3_4
        value_7 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, "Service", "Service", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "prototype", True)
        value_10 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, "Service", "Service", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "resolveIntercept", True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_12, True)
        local_t2p_l20_414de710bd_13 = value_13
        value_15 = local_t2p_l20_414de710bd_13
        value_16 = "call"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l21_5df930dc86_18 = value_18
        value_20 = local_t2p_l20_414de710bd_13
        value_21 = local_t2p_l21_5df930dc86_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l22_ac72df1520_22 = value_22
        value_24 = local_t2p_l22_ac72df1520_22
        value_25 = local_t2p_l20_414de710bd_13
        value_26 = local_t2p_l21_5df930dc86_18
        value_27 = local_t2p_l17_abcbcd630c_1
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l23_70c7383ef8_29 = _Cell(value_29)
        value_31 = local_t2p_l23_70c7383ef8_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_32, True)
        value_34 = value_33
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_34, True)
        value_36 = local_t2p_l19_4c1a73dcb3_4
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "await", True)
        local_t2p_l24_80c640f929_38 = value_38
        value_40 = local_t2p_l24_80c640f929_38
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_43 = local_t2p_l17_abcbcd630c_1
            local_t2p_l25_e68f9c066f_43 = value_43
            value_45 = local_t2p_l25_e68f9c066f_43
            value_46 = "getTasks"
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
            value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
            local_t2p_l26_3953cfda15_48 = value_48
            value_50 = local_t2p_l25_e68f9c066f_43
            value_51 = local_t2p_l26_3953cfda15_48
            value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
            local_t2p_l27_bbe1d21ecf_52 = value_52
            value_54 = local_t2p_l27_bbe1d21ecf_52
            value_55 = local_t2p_l25_e68f9c066f_43
            value_56 = local_t2p_l26_3953cfda15_48
            value_57 = _Vector([], 0)
            local_t2p_l28_fa5f01525c_57 = _Cell(value_57)
            value_59 = local_t2p_l28_fa5f01525c_57
            value_60 = value_59
            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_60, True)
            value_62 = value_61
            value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "length", True)
            value_42 = value_63
        else:
            value_64 = local_t2p_l24_80c640f929_38
            value_42 = value_64
        value_65 = value_42
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
        if value_66:
            value_67 = False
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
            return value_68
        else:
            pass
        value_69 = True
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
        return value_70
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_71
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_loader_src_index_ts_t2p_call_7496_cda93cfbc2(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_7496_cda93cfbc2"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
        local_t2p_l31_c45a39a612_2 = local_t2p_l31_c45a39a612_2._value if not local_t2p_l31_c45a39a612_2._state else local_t2p_l31_c45a39a612_2.get()
    try:
        value_5 = local_t2p_l29_4c5d1997b2_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l31_c45a39a612_2
        value_8 = local_t2p_l30_f4b3324412_1
        value_9 = _Cell(value_8)
        value_10 = fn_vendor_loader_src_index_ts_t2p_method_74_b656d73747(state, value_6, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_method_76_12c0ef6166 = False
def fn_vendor_loader_src_index_ts_t2p_method_76_12c0ef6166(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, local_t2p_l37_91a9f6584d_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_76_12c0ef6166"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
        local_t2p_l37_91a9f6584d_4 = local_t2p_l37_91a9f6584d_4._value if not local_t2p_l37_91a9f6584d_4._state else local_t2p_l37_91a9f6584d_4.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_76_12c0ef6166, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_76_12c0ef6166:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_method_76_12c0ef6166 = True
    try:
        value_6 = local_t2p_l36_817f2a98e4_3
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "options", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "group", True)
        local_t2p_l38_1ba6fabe56_8 = value_8
        value_10 = local_t2p_l38_1ba6fabe56_8
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_13 = local_t2p_l38_1ba6fabe56_8
            value_12 = value_13
        else:
            value_14 = local_t2p_l36_817f2a98e4_3
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "parent", True)
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "tree", True)
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "enableLogs", True)
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
            value_19 = not (value_18)
            value_20 = value_19
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
            value_12 = value_21
        value_22 = value_12
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_24
        else:
            pass
        value_25 = local_t2p_l34_ff37ecc8ca_1
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "ctx", True)
        value_27 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_27, "Context", "Context", True)
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "root", True)
        value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_26, value_29, True)
        local_t2p_l39_f5e4bdac94_30 = value_30
        value_32 = local_t2p_l39_f5e4bdac94_30
        value_33 = "logger"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l40_8779ef86a9_35 = value_35
        value_37 = local_t2p_l39_f5e4bdac94_30
        value_38 = local_t2p_l40_8779ef86a9_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l41_2e65edf862_39 = value_39
        value_41 = local_t2p_l41_2e65edf862_39
        value_42 = value_41.tag
        value_43 = value_42 == 0
        value_44 = value_43
        if not value_43:
            value_45 = local_t2p_l41_2e65edf862_39
            value_46 = value_45.tag
            value_47 = value_46 == 1
            value_44 = value_47
        if value_44:
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_48 = value_49
        else:
            value_50 = local_t2p_l41_2e65edf862_39
            value_51 = local_t2p_l39_f5e4bdac94_30
            value_52 = local_t2p_l40_8779ef86a9_35
            value_53 = "loader"
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l42_cf6373f4d7_56 = _Cell(value_56)
            value_58 = local_t2p_l42_cf6373f4d7_56
            value_59 = value_58
            value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_59, True)
            local_t2p_l43_afdf41e8b9_60 = value_60
            value_62 = local_t2p_l43_afdf41e8b9_60
            value_63 = "info"
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
            local_t2p_l44_98e87f3811_65 = value_65
            value_67 = local_t2p_l43_afdf41e8b9_60
            value_68 = local_t2p_l44_98e87f3811_65
            value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
            local_t2p_l45_43479e4ff3_69 = value_69
            value_71 = local_t2p_l45_43479e4ff3_69
            value_72 = local_t2p_l43_afdf41e8b9_60
            value_73 = local_t2p_l44_98e87f3811_65
            value_74 = "%s plugin %C"
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
            value_76 = _Cell(value_75)
            value_77 = local_t2p_l37_91a9f6584d_4
            value_78 = _Cell(value_77)
            value_79 = local_t2p_l36_817f2a98e4_3
            value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "options", True)
            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "name", True)
            value_82 = _Cell(value_81)
            value_83 = _Vector([value_76, value_78, value_82], 3)
            local_t2p_l46_1d7e83e9bb_83 = _Cell(value_83)
            value_85 = local_t2p_l46_1d7e83e9bb_83
            value_86 = value_85
            value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_86, True)
            value_88 = value_87
            value_48 = value_88
        value_89 = value_48
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_90
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f = False
def fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l49_dfa465f779_2 = local_t2p_l49_dfa465f779_2._value if not local_t2p_l49_dfa465f779_2._state else local_t2p_l49_dfa465f779_2.get()
        local_t2p_l50_a93244f920_3 = local_t2p_l50_a93244f920_3._value if not local_t2p_l50_a93244f920_3._state else local_t2p_l50_a93244f920_3.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_7692_46fae9456f = True
    try:
        value_5 = local_t2p_l47_e24738c294_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l49_dfa465f779_2
        value_8 = local_t2p_l48_6e13c3f6c3_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l50_a93244f920_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = local_t2p_l50_a93244f920_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        value_14 = fn_vendor_loader_src_index_ts_t2p_method_76_12c0ef6166(state, value_6, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_method_79_909b9e1535 = False
def fn_vendor_loader_src_index_ts_t2p_method_79_909b9e1535(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2, local_t2p_l54_0591951947_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_79_909b9e1535"
    if not _by_value:
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
        local_t2p_l54_0591951947_3 = local_t2p_l54_0591951947_3._value if not local_t2p_l54_0591951947_3._state else local_t2p_l54_0591951947_3.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_79_909b9e1535, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_79_909b9e1535:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_method_79_909b9e1535 = True
    try:
        value_5 = local_t2p_l54_0591951947_3
        local_t2p_l55_88de113ff7_5 = value_5
        value_7 = local_t2p_l55_88de113ff7_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = local_t2p_l52_4223434bf1_1
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "ctx", True)
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "fiber", True)
            value_10 = value_13
        else:
            value_14 = local_t2p_l55_88de113ff7_5
            value_10 = value_14
        value_15 = value_10
        local_t2p_l56_3eec12e389_15 = _Cell(value_15)
        while True:
            value_17 = 1.0
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "next", False, True)
                local_t2p_l57_b6d032597d_21 = value_21
                value_23 = local_t2p_l56_3eec12e389_15._value if not local_t2p_l56_3eec12e389_15._state else local_t2p_l56_3eec12e389_15.get()
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "entry", True)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
                if value_25:
                    value_26 = local_t2p_l56_3eec12e389_15._value if not local_t2p_l56_3eec12e389_15._state else local_t2p_l56_3eec12e389_15.get()
                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "entry", True)
                    value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "id", True)
                    return value_28
                else:
                    pass
                value_29 = local_t2p_l57_b6d032597d_21
                value_30 = local_t2p_l56_3eec12e389_15._value if not local_t2p_l56_3eec12e389_15._state else local_t2p_l56_3eec12e389_15.get()
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "parent", True)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "fiber", True)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_32, True)
                value_34 = local_t2p_l56_3eec12e389_15._value if not local_t2p_l56_3eec12e389_15._state else local_t2p_l56_3eec12e389_15.get()
                value_35 = local_t2p_l57_b6d032597d_21
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_36, True)
                value_38 = value_37
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
                if value_40:
                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_41
                else:
                    pass
                value_42 = local_t2p_l57_b6d032597d_21
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
                local_t2p_l58_6c79e4146d_43 = value_43
                value_45 = local_t2p_l58_6c79e4146d_43
                local_t2p_l56_3eec12e389_15._value = value_45
                local_t2p_l56_3eec12e389_15._state = 0
                value_46 = local_t2p_l58_6c79e4146d_43
                value_47 = value_46
                value_48 = value_47
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6 = False
def fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
        local_t2p_l61_2f58a2b6a6_2 = local_t2p_l61_2f58a2b6a6_2._value if not local_t2p_l61_2f58a2b6a6_2._state else local_t2p_l61_2f58a2b6a6_2.get()
        local_t2p_l62_b3013a9588_3 = local_t2p_l62_b3013a9588_3._value if not local_t2p_l62_b3013a9588_3._state else local_t2p_l62_b3013a9588_3.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_7962_c510c893f6 = True
    try:
        value_5 = local_t2p_l59_1390630493_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l61_2f58a2b6a6_2
        value_8 = local_t2p_l60_9f8a8b22eb_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l62_b3013a9588_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = fn_vendor_loader_src_index_ts_t2p_method_79_909b9e1535(state, value_6, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_method_82_891720a8ed = False
def fn_vendor_loader_src_index_ts_t2p_method_82_891720a8ed(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_82_891720a8ed"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_82_891720a8ed, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_82_891720a8ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_method_82_891720a8ed = True
    _leaf_result = None
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_4
    return _leaf_result

def fn_vendor_loader_src_index_ts_t2p_call_8237_3562cf2e88(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_8237_3562cf2e88"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
        local_t2p_l68_7c1e8a52bd_2 = local_t2p_l68_7c1e8a52bd_2._value if not local_t2p_l68_7c1e8a52bd_2._state else local_t2p_l68_7c1e8a52bd_2.get()
    try:
        value_5 = local_t2p_l66_5e235f308e_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l68_7c1e8a52bd_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l67_c324e1f797_1
        value_10 = _Cell(value_9)
        value_11 = fn_vendor_loader_src_index_ts_t2p_method_82_891720a8ed(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_method_83_e2ceefb6d8 = False
def fn_vendor_loader_src_index_ts_t2p_method_83_e2ceefb6d8(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_method_83_e2ceefb6d8"
    global _linked_fn_vendor_loader_src_index_ts_t2p_method_83_e2ceefb6d8, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_method_83_e2ceefb6d8:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_method_83_e2ceefb6d8 = True
    try:
        value_5 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, "isNullable", "isNullable", True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l74_dfd2936577_10 = _Cell(value_10)
        value_12 = local_t2p_l74_dfd2936577_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_13, "isNullable", True, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
            return value_16
        else:
            pass
        value_17 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "default", True)
        local_t2p_l75_8904cfc5f1_18 = value_18
        value_20 = local_t2p_l75_8904cfc5f1_18
        value_21 = value_20.tag
        value_22 = value_21 == 0
        value_23 = value_22
        if not value_22:
            value_24 = local_t2p_l75_8904cfc5f1_18
            value_25 = value_24.tag
            value_26 = value_25 == 1
            value_23 = value_26
        if value_23:
            value_28 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
            value_27 = value_28
        else:
            value_29 = local_t2p_l75_8904cfc5f1_18
            value_27 = value_29
        value_30 = value_27
        local_t2p_l76_7abea40ec6_30 = value_30
        value_32 = local_t2p_l76_7abea40ec6_30
        local_t2p_l73_0c46b7f83c_3._value = value_32
        local_t2p_l73_0c46b7f83c_3._state = 0
        value_33 = local_t2p_l76_7abea40ec6_30
        value_34 = value_33
        value_35 = value_34
        value_36 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "__esModule", True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        value_39 = not (value_38)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_43 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
            return value_43
        else:
            pass
        value_44 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "default", True)
        local_t2p_l77_93acd82ba8_45 = value_45
        value_47 = local_t2p_l77_93acd82ba8_45
        value_48 = value_47.tag
        value_49 = value_48 == 0
        value_50 = value_49
        if not value_49:
            value_51 = local_t2p_l77_93acd82ba8_45
            value_52 = value_51.tag
            value_53 = value_52 == 1
            value_50 = value_53
        if value_50:
            value_55 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
            value_54 = value_55
        else:
            value_56 = local_t2p_l77_93acd82ba8_45
            value_54 = value_56
        value_57 = value_54
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5 = False
def fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
        local_t2p_l79_e582939d8a_1 = local_t2p_l79_e582939d8a_1._value if not local_t2p_l79_e582939d8a_1._state else local_t2p_l79_e582939d8a_1.get()
        local_t2p_l80_57d75c6e32_2 = local_t2p_l80_57d75c6e32_2._value if not local_t2p_l80_57d75c6e32_2._state else local_t2p_l80_57d75c6e32_2.get()
        local_t2p_l81_ac80d6242e_3 = local_t2p_l81_ac80d6242e_3._value if not local_t2p_l81_ac80d6242e_3._state else local_t2p_l81_ac80d6242e_3.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_8328_87134adeb5 = True
    try:
        value_5 = local_t2p_l78_74f2c69a00_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l80_57d75c6e32_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l79_e582939d8a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l81_ac80d6242e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = fn_vendor_loader_src_index_ts_t2p_method_83_e2ceefb6d8(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8 = False
def fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8"
    if not _by_value:
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
        local_t2p_l87_b8501ed3b0_5 = local_t2p_l87_b8501ed3b0_5._value if not local_t2p_l87_b8501ed3b0_5._state else local_t2p_l87_b8501ed3b0_5.get()
        local_t2p_l88_53a4f681e3_6 = local_t2p_l88_53a4f681e3_6._value if not local_t2p_l88_53a4f681e3_6._state else local_t2p_l88_53a4f681e3_6.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8 = True
    try:
        value_8 = local_t2p_l87_b8501ed3b0_5
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "entry", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l89_8ab40717a2_13 = value_13
        value_15 = local_t2p_l89_8ab40717a2_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l89_8ab40717a2_13
            value_17 = value_18
        else:
            value_19 = local_t2p_l87_b8501ed3b0_5
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "parent", True)
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "fiber", True)
            local_t2p_l90_7eadb0def4_21 = value_21
            value_23 = local_t2p_l90_7eadb0def4_21
            value_24 = value_23.tag
            value_25 = value_24 == 0
            value_26 = value_25
            if not value_25:
                value_27 = local_t2p_l90_7eadb0def4_21
                value_28 = value_27.tag
                value_29 = value_28 == 1
                value_26 = value_29
            if value_26:
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_30 = value_31
            else:
                value_32 = local_t2p_l90_7eadb0def4_21
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "entry", True)
                value_30 = value_33
            value_34 = value_30
            value_35 = local_t2p_l87_b8501ed3b0_5
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "entry", True)
            value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_36, True)
            value_38 = value_37
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
            value_17 = value_39
        value_40 = value_17
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = local_t2p_l88_53a4f681e3_6
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_44 = _Vector([], 0)
            local_t2p_l91_73f9084c56_44 = _Cell(value_44)
            value_46 = local_t2p_l91_73f9084c56_44
            value_47 = value_46
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_42, value_43, value_47, "next", True, True)
            raise _Return(value_48)
        else:
            pass
        value_49 = None
        try:
            try:
                value_51 = local_t2p_l88_53a4f681e3_6
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_53 = _Vector([], 0)
                local_t2p_l92_887e886a3b_53 = _Cell(value_53)
                value_55 = local_t2p_l92_887e886a3b_53
                value_56 = value_55
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_51, value_52, value_56, "next", True, True)
                raise _Return(value_57)
            except _Thrown as value_50:
                if value_50.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l93_bae8f70828_57 = _Cell(value_50.value)
                    def value_59():
                        nonlocal local_t2p_l83_8862fa430a_1, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6
                        value_60 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
                        value_60 = value_60._value if not value_60._state else value_60.get()
                        value_61 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_60, "ValidationError", "ValidationError", True)
                        local_t2p_l94_457d2acd90_61 = value_61
                        value_63 = local_t2p_l94_457d2acd90_61
                        value_64 = "is"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_63, value_65, True)
                        local_t2p_l95_83189293b8_66 = value_66
                        value_68 = local_t2p_l94_457d2acd90_61
                        value_69 = local_t2p_l95_83189293b8_66
                        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_69, True)
                        local_t2p_l96_15cb31a92e_70 = value_70
                        value_72 = local_t2p_l96_15cb31a92e_70
                        value_73 = local_t2p_l94_457d2acd90_61
                        value_74 = local_t2p_l95_83189293b8_66
                        value_75 = local_t2p_l93_bae8f70828_57._value if not local_t2p_l93_bae8f70828_57._state else local_t2p_l93_bae8f70828_57.get()
                        value_76 = _Cell(value_75)
                        value_77 = _Vector([value_76], 1)
                        local_t2p_l97_710aa6b62f_77 = _Cell(value_77)
                        value_79 = local_t2p_l97_710aa6b62f_77
                        value_80 = value_79
                        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_73, value_74, value_80, True)
                        value_82 = value_81
                        return value_82
                    value_83 = value_59()
                    local_t2p_l98_fb80d8a83a_83 = value_83
                    value_85 = local_t2p_l98_fb80d8a83a_83
                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
                    if value_86:
                        def value_88():
                            nonlocal local_t2p_l83_8862fa430a_1, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6
                            value_89 = local_t2p_l83_8862fa430a_1
                            value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
                            local_t2p_l99_92f082e013_90 = value_90
                            value_92 = local_t2p_l99_92f082e013_90
                            value_93 = "get"
                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                            value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_92, value_94, True)
                            local_t2p_l100_b145b592de_95 = value_95
                            value_97 = local_t2p_l99_92f082e013_90
                            value_98 = local_t2p_l100_b145b592de_95
                            value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_97, value_98, True)
                            local_t2p_l101_11840e347f_99 = value_99
                            value_101 = local_t2p_l101_11840e347f_99
                            value_102 = local_t2p_l99_92f082e013_90
                            value_103 = local_t2p_l100_b145b592de_95
                            value_104 = local_t2p_l87_b8501ed3b0_5
                            value_105 = _Cell(value_104)
                            value_106 = _Vector([value_105], 1)
                            local_t2p_l102_cfdbf1cea5_106 = _Cell(value_106)
                            value_108 = local_t2p_l102_cfdbf1cea5_106
                            value_109 = value_108
                            value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_101, value_102, value_103, value_109, True)
                            value_111 = value_110
                            return value_111
                        value_112 = value_88()
                        value_113 = local_t2p_l87_b8501ed3b0_5
                        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_113, "entry", True)
                        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "options", True)
                        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, "config", True)
                        value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_112, value_116, True)
                        value_118 = value_117
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
                        value_87 = value_119
                    else:
                        value_120 = local_t2p_l98_fb80d8a83a_83
                        value_87 = value_120
                    value_121 = value_87
                    value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121, True)
                    if value_122:
                        def value_123():
                            nonlocal local_t2p_l83_8862fa430a_1, local_t2p_l87_b8501ed3b0_5, local_t2p_l88_53a4f681e3_6
                            value_124 = local_t2p_l87_b8501ed3b0_5
                            value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_124, "entry", True)
                            local_t2p_l103_c6600a5705_125 = value_125
                            value_127 = local_t2p_l103_c6600a5705_125
                            value_128 = "traceValidation"
                            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                            value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_127, value_129, True)
                            local_t2p_l104_7e36effbcb_130 = value_130
                            value_132 = local_t2p_l103_c6600a5705_125
                            value_133 = local_t2p_l104_7e36effbcb_130
                            value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_132, value_133, True)
                            local_t2p_l105_94afa48e74_134 = value_134
                            value_136 = local_t2p_l105_94afa48e74_134
                            value_137 = local_t2p_l103_c6600a5705_125
                            value_138 = local_t2p_l104_7e36effbcb_130
                            value_139 = local_t2p_l93_bae8f70828_57._value if not local_t2p_l93_bae8f70828_57._state else local_t2p_l93_bae8f70828_57.get()
                            value_140 = _Cell(value_139)
                            value_141 = _Vector([value_140], 1)
                            local_t2p_l106_ce297db04e_141 = _Cell(value_141)
                            value_143 = local_t2p_l106_ce297db04e_141
                            value_144 = value_143
                            value_145 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_136, value_137, value_138, value_144, True)
                            value_146 = value_145
                        value_123()
                    else:
                        pass
                    value_147 = local_t2p_l93_bae8f70828_57._value if not local_t2p_l93_bae8f70828_57._state else local_t2p_l93_bae8f70828_57.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_147, True)
                else:
                    raise
        except BaseException as value_50:
            value_49 = value_50
        if not isinstance(value_49, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_49):
                    pass
            except BaseException as value_50:
                value_49 = value_50
        if value_49 is not None:
            raise value_49
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_148)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc = False
def fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, local_t2p_l109_9cb708f1bd_2, local_t2p_l110_ea352cdc7a_3, local_t2p_l111_90fcc95819_4, local_t2p_l112_d2555c70f0_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc"
    if not _by_value:
        local_t2p_l107_4e12ac27c8_0 = local_t2p_l107_4e12ac27c8_0._value if not local_t2p_l107_4e12ac27c8_0._state else local_t2p_l107_4e12ac27c8_0.get()
        local_t2p_l108_d9cd7b3475_1 = local_t2p_l108_d9cd7b3475_1._value if not local_t2p_l108_d9cd7b3475_1._state else local_t2p_l108_d9cd7b3475_1.get()
        local_t2p_l109_9cb708f1bd_2 = local_t2p_l109_9cb708f1bd_2._value if not local_t2p_l109_9cb708f1bd_2._state else local_t2p_l109_9cb708f1bd_2.get()
        local_t2p_l110_ea352cdc7a_3 = local_t2p_l110_ea352cdc7a_3._value if not local_t2p_l110_ea352cdc7a_3._state else local_t2p_l110_ea352cdc7a_3.get()
        local_t2p_l112_d2555c70f0_5 = local_t2p_l112_d2555c70f0_5._value if not local_t2p_l112_d2555c70f0_5._state else local_t2p_l112_d2555c70f0_5.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc = True
    try:
        value_7 = local_t2p_l107_4e12ac27c8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l108_d9cd7b3475_1
        value_10 = local_t2p_l112_d2555c70f0_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l109_9cb708f1bd_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l110_ea352cdc7a_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l112_d2555c70f0_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l112_d2555c70f0_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = fn_vendor_loader_src_index_ts_t2p_fn_3777___9ed0e513d8(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44 = False
def fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3, local_t2p_l117_eddef7ff3e_4, local_t2p_l118_0f6ac37989_5, local_t2p_l119_ee62bc8e3f_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_1 = local_t2p_l114_c1b047f1d0_1._value if not local_t2p_l114_c1b047f1d0_1._state else local_t2p_l114_c1b047f1d0_1.get()
        local_t2p_l118_0f6ac37989_5 = local_t2p_l118_0f6ac37989_5._value if not local_t2p_l118_0f6ac37989_5._state else local_t2p_l118_0f6ac37989_5.get()
        local_t2p_l119_ee62bc8e3f_6 = local_t2p_l119_ee62bc8e3f_6._value if not local_t2p_l119_ee62bc8e3f_6._state else local_t2p_l119_ee62bc8e3f_6.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44, unit_3d0c4d3b503e, unit_4851991deb95, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f0ba9b9a908a, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "config", False, True)
        local_t2p_l120_83e9545801_8 = value_8
        value_10 = local_t2p_l120_83e9545801_8
        value_11 = local_t2p_l119_ee62bc8e3f_6
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _Vector([], 0)
        local_t2p_l121_e79894b9e9_13 = _Cell(value_13)
        value_15 = local_t2p_l121_e79894b9e9_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_16, "next", True, True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_17, True)
        value_19 = local_t2p_l118_0f6ac37989_5
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "entry", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        value_22 = not (value_21)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        local_t2p_l122_6062ad4e09_24 = value_24
        value_26 = local_t2p_l122_6062ad4e09_24
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_29 = local_t2p_l122_6062ad4e09_24
            value_28 = value_29
        else:
            value_30 = local_t2p_l118_0f6ac37989_5
            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "parent", True)
            value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "fiber", True)
            local_t2p_l123_b768544202_32 = value_32
            value_34 = local_t2p_l123_b768544202_32
            value_35 = value_34.tag
            value_36 = value_35 == 0
            value_37 = value_36
            if not value_36:
                value_38 = local_t2p_l123_b768544202_32
                value_39 = value_38.tag
                value_40 = value_39 == 1
                value_37 = value_40
            if value_37:
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_41 = value_42
            else:
                value_43 = local_t2p_l123_b768544202_32
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "entry", True)
                value_41 = value_44
            value_45 = value_41
            value_46 = local_t2p_l118_0f6ac37989_5
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "entry", True)
            value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_47, True)
            value_49 = value_48
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
            value_28 = value_50
        value_51 = value_28
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        if value_52:
            value_53 = local_t2p_l120_83e9545801_8
            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
            return value_54
        else:
            pass
        value_55 = local_t2p_l114_c1b047f1d0_1
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        local_t2p_l124_90f030d837_56 = value_56
        value_58 = local_t2p_l124_90f030d837_56
        value_59 = "set"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l125_dfc203f750_61 = value_61
        value_63 = local_t2p_l124_90f030d837_56
        value_64 = local_t2p_l125_dfc203f750_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l126_a538c967b7_65 = value_65
        value_67 = local_t2p_l126_a538c967b7_65
        value_68 = local_t2p_l124_90f030d837_56
        value_69 = local_t2p_l125_dfc203f750_61
        value_70 = local_t2p_l118_0f6ac37989_5
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l120_83e9545801_8
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
        value_74 = _Cell(value_73)
        value_75 = _Vector([value_71, value_74], 2)
        local_t2p_l127_ca7e0756c7_75 = _Cell(value_75)
        value_77 = local_t2p_l127_ca7e0756c7_75
        value_78 = value_77
        value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_78, True)
        value_80 = value_79
        value_81 = local_t2p_l118_0f6ac37989_5
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "runtime", True)
        local_t2p_l128_3a025aedb1_82 = value_82
        value_84 = local_t2p_l128_3a025aedb1_82
        value_85 = value_84.tag
        value_86 = value_85 == 0
        value_87 = value_86
        if not value_86:
            value_88 = local_t2p_l128_3a025aedb1_82
            value_89 = value_88.tag
            value_90 = value_89 == 1
            value_87 = value_90
        if value_87:
            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_91 = value_92
        else:
            value_93 = local_t2p_l128_3a025aedb1_82
            value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "callback", True)
            value_95 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
            value_95 = value_95._value if not value_95._state else value_95.get()
            value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_95, "EntryGroup", "EntryGroup", True)
            value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "key", True)
            value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_94, value_97, True)
            value_91 = value_98
        value_99 = value_91
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
        if value_100:
            value_101 = local_t2p_l120_83e9545801_8
            value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101, True)
            return value_102
        else:
            pass
        value_103 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_103 = value_103._value if not value_103._state else value_103.get()
        value_104 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_103, "interpolate", "interpolate", True)
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_106 = local_t2p_l118_0f6ac37989_5
        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "ctx", True)
        value_108 = _Cell(value_107)
        value_109 = local_t2p_l120_83e9545801_8
        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
        value_111 = _Cell(value_110)
        value_112 = _Vector([value_108, value_111], 2)
        local_t2p_l129_56603719a4_112 = _Cell(value_112)
        value_114 = local_t2p_l129_56603719a4_112
        value_115 = value_114
        value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_104, value_105, value_115, "interpolate", True, True)
        return value_116
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_117
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72 = False
def fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4, local_t2p_l135_096085a258_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72"
    if not _by_value:
        local_t2p_l130_57da4bd172_0 = local_t2p_l130_57da4bd172_0._value if not local_t2p_l130_57da4bd172_0._state else local_t2p_l130_57da4bd172_0.get()
        local_t2p_l131_8161343142_1 = local_t2p_l131_8161343142_1._value if not local_t2p_l131_8161343142_1._state else local_t2p_l131_8161343142_1.get()
        local_t2p_l132_5f21fb8a24_2 = local_t2p_l132_5f21fb8a24_2._value if not local_t2p_l132_5f21fb8a24_2._state else local_t2p_l132_5f21fb8a24_2.get()
        local_t2p_l133_93c8fd8dd5_3 = local_t2p_l133_93c8fd8dd5_3._value if not local_t2p_l133_93c8fd8dd5_3._state else local_t2p_l133_93c8fd8dd5_3.get()
        local_t2p_l135_096085a258_5 = local_t2p_l135_096085a258_5._value if not local_t2p_l135_096085a258_5._state else local_t2p_l135_096085a258_5.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72 = True
    try:
        value_7 = local_t2p_l130_57da4bd172_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l131_8161343142_1
        value_10 = local_t2p_l135_096085a258_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l132_5f21fb8a24_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l133_93c8fd8dd5_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l135_096085a258_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l135_096085a258_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = fn_vendor_loader_src_index_ts_t2p_fn_4324___45b2eccc44(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe = False
def fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l141_870182163f_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe"
    if not _by_value:
        local_t2p_l140_e536a2cffc_4 = local_t2p_l140_e536a2cffc_4._value if not local_t2p_l140_e536a2cffc_4._state else local_t2p_l140_e536a2cffc_4.get()
        local_t2p_l141_870182163f_5 = local_t2p_l141_870182163f_5._value if not local_t2p_l141_870182163f_5._state else local_t2p_l141_870182163f_5.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "schema", False, True)
        local_t2p_l142_7614050236_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "unparse", False, True)
        local_t2p_l143_6d81c35155_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l144_afba9a0f90_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "legacy", False, True)
        local_t2p_l145_0cd52f4c23_13 = value_13
        value_15 = local_t2p_l140_e536a2cffc_4
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "entry", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        value_18 = not (value_17)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        local_t2p_l146_e0c98ecf34_20 = value_20
        value_22 = local_t2p_l146_e0c98ecf34_20
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_25 = local_t2p_l146_e0c98ecf34_20
            value_24 = value_25
        else:
            value_26 = local_t2p_l140_e536a2cffc_4
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "parent", True)
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "fiber", True)
            local_t2p_l147_f90dc91665_28 = value_28
            value_30 = local_t2p_l147_f90dc91665_28
            value_31 = value_30.tag
            value_32 = value_31 == 0
            value_33 = value_32
            if not value_32:
                value_34 = local_t2p_l147_f90dc91665_28
                value_35 = value_34.tag
                value_36 = value_35 == 1
                value_33 = value_36
            if value_33:
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_37 = value_38
            else:
                value_39 = local_t2p_l147_f90dc91665_28
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "entry", True)
                value_37 = value_40
            value_41 = value_37
            value_42 = local_t2p_l140_e536a2cffc_4
            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "entry", True)
            value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_41, value_43, True)
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            value_24 = value_46
        value_47 = value_24
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_49
        else:
            pass
        value_50 = local_t2p_l142_7614050236_7
        value_51 = local_t2p_l140_e536a2cffc_4
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "runtime", True)
        local_t2p_l148_6d4368a803_52 = value_52
        value_54 = local_t2p_l148_6d4368a803_52
        value_55 = value_54.tag
        value_56 = value_55 == 0
        value_57 = value_56
        if not value_56:
            value_58 = local_t2p_l148_6d4368a803_52
            value_59 = value_58.tag
            value_60 = value_59 == 1
            value_57 = value_60
        if value_57:
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_61 = value_62
        else:
            value_63 = local_t2p_l148_6d4368a803_52
            value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "Config", True)
            value_61 = value_64
        value_65 = value_61
        value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_65, True)
        value_67 = local_t2p_l143_6d81c35155_9
        value_68 = local_t2p_l142_7614050236_7
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        local_t2p_l149_a3697c3e83_69 = value_69
        value_71 = local_t2p_l149_a3697c3e83_69
        value_72 = value_71.tag
        value_73 = value_72 == 0
        value_74 = value_73
        if not value_73:
            value_75 = local_t2p_l149_a3697c3e83_69
            value_76 = value_75.tag
            value_77 = value_76 == 1
            value_74 = value_77
        if value_74:
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_78 = value_79
        else:
            value_80 = local_t2p_l149_a3697c3e83_69
            value_81 = "simplify"
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
            value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_80, value_82, True)
            value_78 = value_83
        value_84 = value_78
        value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_84, True)
        value_86 = local_t2p_l140_e536a2cffc_4
        value_87 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_86, True)
        local_t2p_l150_e87f8ce08f_87 = value_87
        value_89 = local_t2p_l144_afba9a0f90_11
        value_90 = local_t2p_l150_e87f8ce08f_87
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "entry", True)
        value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_91, True)
        value_93 = local_t2p_l145_0cd52f4c23_13
        value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l151_9fc4f6207a_94 = value_94
        value_96 = local_t2p_l151_9fc4f6207a_94
        value_97 = local_t2p_l144_afba9a0f90_11
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "options", True)
        value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_96, value_99, True)
        value_101 = local_t2p_l151_9fc4f6207a_94
        value_102 = value_101
        value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_93, value_102, True)
        value_104 = local_t2p_l144_afba9a0f90_11
        value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104, True)
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_105, "options", True)
        local_t2p_l152_3241db987f_106 = value_106
        value_108 = "config"
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
        local_t2p_l153_32630c5be0_109 = value_109
        value_111 = local_t2p_l143_6d81c35155_9
        value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_112, True)
        if value_113:
            value_115 = local_t2p_l143_6d81c35155_9
            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
            local_t2p_l154_d6377fcd0c_116 = value_116
            value_118 = local_t2p_l154_d6377fcd0c_116
            value_119 = "call"
            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
            value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_118, value_120, True)
            local_t2p_l155_a896252f35_121 = value_121
            value_123 = local_t2p_l154_d6377fcd0c_116
            value_124 = local_t2p_l155_a896252f35_121
            value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_123, value_124, True)
            local_t2p_l156_cfe87aebb9_125 = value_125
            value_127 = local_t2p_l156_cfe87aebb9_125
            value_128 = local_t2p_l154_d6377fcd0c_116
            value_129 = local_t2p_l155_a896252f35_121
            value_130 = local_t2p_l142_7614050236_7
            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
            value_132 = _Cell(value_131)
            value_133 = local_t2p_l141_870182163f_5
            value_134 = _Cell(value_133)
            value_135 = _Vector([value_132, value_134], 2)
            local_t2p_l157_50fb04dc1b_135 = _Cell(value_135)
            value_137 = local_t2p_l157_50fb04dc1b_135
            value_138 = value_137
            value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_127, value_128, value_129, value_138, True)
            value_140 = value_139
            value_114 = value_140
        else:
            value_141 = local_t2p_l141_870182163f_5
            value_114 = value_141
        local_t2p_l158_d72a5b5a82_141 = value_114
        value_143 = local_t2p_l152_3241db987f_106
        value_144 = local_t2p_l153_32630c5be0_109
        value_145 = local_t2p_l158_d72a5b5a82_141
        value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_143, value_144, value_145, True, True)
        value_147 = local_t2p_l158_d72a5b5a82_141
        value_148 = value_147
        value_149 = value_148
        value_150 = local_t2p_l144_afba9a0f90_11
        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "parent", True)
        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "tree", True)
        local_t2p_l159_6525af1b89_153 = value_153
        value_155 = local_t2p_l159_6525af1b89_153
        value_156 = "commit"
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
        value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_155, value_157, True)
        local_t2p_l160_dba3228c45_158 = value_158
        value_160 = local_t2p_l159_6525af1b89_153
        value_161 = local_t2p_l160_dba3228c45_158
        value_162 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_160, value_161, True)
        local_t2p_l161_56399994a4_162 = value_162
        value_164 = local_t2p_l161_56399994a4_162
        value_165 = local_t2p_l159_6525af1b89_153
        value_166 = local_t2p_l160_dba3228c45_158
        value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l162_8080691cd2_167 = value_167
        value_169 = local_t2p_l162_8080691cd2_167
        value_170 = local_t2p_l144_afba9a0f90_11
        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
        value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, "options", True)
        value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "id", True)
        value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_169, "id", value_173, True)
        value_175 = local_t2p_l162_8080691cd2_167
        value_176 = local_t2p_l144_afba9a0f90_11
        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
        value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_177, "parent", True)
        value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_175, "group", value_178, True)
        value_180 = local_t2p_l162_8080691cd2_167
        value_181 = local_t2p_l144_afba9a0f90_11
        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181, True)
        value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_182, "options", True)
        value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_180, "options", value_183, True)
        value_185 = local_t2p_l162_8080691cd2_167
        value_186 = local_t2p_l145_0cd52f4c23_13
        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186, True)
        value_188 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_185, "legacy", value_187, True)
        value_189 = local_t2p_l162_8080691cd2_167
        value_190 = value_189
        value_191 = _Cell(value_190)
        value_192 = _Vector([value_191], 1)
        local_t2p_l163_2b47db7f96_192 = _Cell(value_192)
        value_194 = local_t2p_l163_2b47db7f96_192
        value_195 = value_194
        value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_164, value_165, value_166, value_195, True)
        value_197 = value_196
        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_198
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0 = False
def fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0(state, local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3, local_t2p_l168_b0cb593167_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0"
    if not _by_value:
        local_t2p_l164_eedf7b2887_0 = local_t2p_l164_eedf7b2887_0._value if not local_t2p_l164_eedf7b2887_0._state else local_t2p_l164_eedf7b2887_0.get()
        local_t2p_l165_e9f40e69ab_1 = local_t2p_l165_e9f40e69ab_1._value if not local_t2p_l165_e9f40e69ab_1._state else local_t2p_l165_e9f40e69ab_1.get()
        local_t2p_l166_17780fbaaa_2 = local_t2p_l166_17780fbaaa_2._value if not local_t2p_l166_17780fbaaa_2._state else local_t2p_l166_17780fbaaa_2.get()
        local_t2p_l168_b0cb593167_4 = local_t2p_l168_b0cb593167_4._value if not local_t2p_l168_b0cb593167_4._state else local_t2p_l168_b0cb593167_4.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0 = True
    try:
        value_6 = local_t2p_l164_eedf7b2887_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l168_b0cb593167_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l165_e9f40e69ab_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l166_17780fbaaa_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l168_b0cb593167_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l168_b0cb593167_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = fn_vendor_loader_src_index_ts_t2p_fn_4712___9026a912fe(state, value_7, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9 = False
def fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5, local_t2p_l175_9a4619eb6b_6, local_t2p_l176_e12fe5541c_7, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9"
    if not _by_value:
        local_t2p_l170_ee05324780_1 = local_t2p_l170_ee05324780_1._value if not local_t2p_l170_ee05324780_1._state else local_t2p_l170_ee05324780_1.get()
        local_t2p_l174_40543aba3e_5 = local_t2p_l174_40543aba3e_5._value if not local_t2p_l174_40543aba3e_5._state else local_t2p_l174_40543aba3e_5.get()
        local_t2p_l176_e12fe5541c_7 = local_t2p_l176_e12fe5541c_7._value if not local_t2p_l176_e12fe5541c_7._state else local_t2p_l176_e12fe5541c_7.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9 = True
    try:
        value_9 = local_t2p_l174_40543aba3e_5
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "entry", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l177_6943ff4e80_14 = value_14
        value_16 = local_t2p_l177_6943ff4e80_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l177_6943ff4e80_14
            value_18 = value_19
        else:
            value_20 = local_t2p_l174_40543aba3e_5
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "parent", True)
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "fiber", True)
            local_t2p_l178_3fae759af4_22 = value_22
            value_24 = local_t2p_l178_3fae759af4_22
            value_25 = value_24.tag
            value_26 = value_25 == 0
            value_27 = value_26
            if not value_26:
                value_28 = local_t2p_l178_3fae759af4_22
                value_29 = value_28.tag
                value_30 = value_29 == 1
                value_27 = value_30
            if value_27:
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_31 = value_32
            else:
                value_33 = local_t2p_l178_3fae759af4_22
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "entry", True)
                value_31 = value_34
            value_35 = value_31
            value_36 = local_t2p_l174_40543aba3e_5
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "entry", True)
            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_35, value_37, True)
            value_39 = value_38
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
            value_18 = value_40
        value_41 = value_18
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_43 = local_t2p_l176_e12fe5541c_7
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_45 = _Vector([], 0)
            local_t2p_l179_3f91bb9e57_45 = _Cell(value_45)
            value_47 = local_t2p_l179_3f91bb9e57_45
            value_48 = value_47
            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_43, value_44, value_48, "next", True, True)
            return value_49
        else:
            pass
        value_50 = local_t2p_l170_ee05324780_1
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        local_t2p_l180_1b5db7117d_51 = value_51
        value_53 = local_t2p_l180_1b5db7117d_51
        value_54 = "showLog"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
        local_t2p_l181_d33c509333_56 = value_56
        value_58 = local_t2p_l180_1b5db7117d_51
        value_59 = local_t2p_l181_d33c509333_56
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
        local_t2p_l182_cadb927072_60 = value_60
        value_62 = local_t2p_l182_cadb927072_60
        value_63 = local_t2p_l180_1b5db7117d_51
        value_64 = local_t2p_l181_d33c509333_56
        value_65 = local_t2p_l174_40543aba3e_5
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "entry", True)
        value_67 = _Cell(value_66)
        value_68 = "reload"
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_67, value_70], 2)
        local_t2p_l183_c8ce4b4dfb_71 = _Cell(value_71)
        value_73 = local_t2p_l183_c8ce4b4dfb_71
        value_74 = value_73
        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_74, True)
        value_76 = value_75
        value_77 = local_t2p_l176_e12fe5541c_7
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_79 = _Vector([], 0)
        local_t2p_l184_b59a86a168_79 = _Cell(value_79)
        value_81 = local_t2p_l184_b59a86a168_79
        value_82 = value_81
        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_77, value_78, value_82, "next", True, True)
        return value_83
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_84
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e = False
def fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e(state, local_t2p_l185_cf50a3ed13_0, local_t2p_l186_9ff616a9ae_1, local_t2p_l187_a8ac76b31e_2, local_t2p_l188_42f5e9db0d_3, local_t2p_l189_8a5c294126_4, local_t2p_l190_f685e4f0ec_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e"
    if not _by_value:
        local_t2p_l185_cf50a3ed13_0 = local_t2p_l185_cf50a3ed13_0._value if not local_t2p_l185_cf50a3ed13_0._state else local_t2p_l185_cf50a3ed13_0.get()
        local_t2p_l186_9ff616a9ae_1 = local_t2p_l186_9ff616a9ae_1._value if not local_t2p_l186_9ff616a9ae_1._state else local_t2p_l186_9ff616a9ae_1.get()
        local_t2p_l187_a8ac76b31e_2 = local_t2p_l187_a8ac76b31e_2._value if not local_t2p_l187_a8ac76b31e_2._state else local_t2p_l187_a8ac76b31e_2.get()
        local_t2p_l188_42f5e9db0d_3 = local_t2p_l188_42f5e9db0d_3._value if not local_t2p_l188_42f5e9db0d_3._state else local_t2p_l188_42f5e9db0d_3.get()
        local_t2p_l189_8a5c294126_4 = local_t2p_l189_8a5c294126_4._value if not local_t2p_l189_8a5c294126_4._state else local_t2p_l189_8a5c294126_4.get()
        local_t2p_l190_f685e4f0ec_5 = local_t2p_l190_f685e4f0ec_5._value if not local_t2p_l190_f685e4f0ec_5._state else local_t2p_l190_f685e4f0ec_5.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e = True
    try:
        value_7 = local_t2p_l185_cf50a3ed13_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l186_9ff616a9ae_1
        value_10 = local_t2p_l190_f685e4f0ec_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l187_a8ac76b31e_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l188_42f5e9db0d_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l189_8a5c294126_4
        value_17 = local_t2p_l190_f685e4f0ec_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l190_f685e4f0ec_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = fn_vendor_loader_src_index_ts_t2p_fn_5192___8e769ca9e9(state, value_8, value_9, value_11, value_13, value_15, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f = False
def fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f(state, local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, local_t2p_l193_447a231ebb_2, local_t2p_l194_cfeac37c04_3, local_t2p_l195_c327a541d6_4, local_t2p_l196_c7afb23433_5, local_t2p_l197_205f8a75d2_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f"
    if not _by_value:
        local_t2p_l192_b4c235048b_1 = local_t2p_l192_b4c235048b_1._value if not local_t2p_l192_b4c235048b_1._state else local_t2p_l192_b4c235048b_1.get()
        local_t2p_l193_447a231ebb_2 = local_t2p_l193_447a231ebb_2._value if not local_t2p_l193_447a231ebb_2._state else local_t2p_l193_447a231ebb_2.get()
        local_t2p_l197_205f8a75d2_6 = local_t2p_l197_205f8a75d2_6._value if not local_t2p_l197_205f8a75d2_6._state else local_t2p_l197_205f8a75d2_6.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_74c57addc6ff, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l198_da5bf2b888_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "legacy", False, True)
        local_t2p_l199_7c77063e68_10 = value_10
        value_12 = local_t2p_l197_205f8a75d2_6
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "parent", True)
        value_14 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_14, "Entry", "Entry", True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "key", True)
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_13, value_16, True)
        local_t2p_l200_41909c15b8_17 = value_17
        value_19 = local_t2p_l200_41909c15b8_17
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_22 = local_t2p_l197_205f8a75d2_6
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "entry", True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
            value_25 = not (value_24)
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
            value_21 = value_27
        else:
            value_28 = local_t2p_l200_41909c15b8_17
            value_21 = value_28
        value_29 = value_21
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_31 = local_t2p_l197_205f8a75d2_6
            local_t2p_l201_6cec617665_31 = value_31
            value_33 = "entry"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            local_t2p_l202_29620d5fd4_34 = value_34
            value_36 = local_t2p_l197_205f8a75d2_6
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "parent", True)
            value_38 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
            value_38 = value_38._value if not value_38._state else value_38.get()
            value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, "Entry", "Entry", True)
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "key", True)
            value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_40, True)
            local_t2p_l203_4e0e49947a_41 = value_41
            value_43 = local_t2p_l201_6cec617665_31
            value_44 = local_t2p_l202_29620d5fd4_34
            value_45 = local_t2p_l203_4e0e49947a_41
            value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_43, value_44, value_45, True, True)
            value_47 = local_t2p_l203_4e0e49947a_41
            value_48 = value_47
            value_49 = value_48
            value_50 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
            value_50 = value_50._value if not value_50._state else value_50.get()
            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_50, "Inject", "Inject", True)
            local_t2p_l204_5d2babe075_51 = value_51
            value_53 = local_t2p_l204_5d2babe075_51
            value_54 = "resolve"
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
            value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
            local_t2p_l205_1523613f66_56 = value_56
            value_58 = local_t2p_l204_5d2babe075_51
            value_59 = local_t2p_l205_1523613f66_56
            value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
            local_t2p_l206_5d7f623191_60 = value_60
            value_62 = local_t2p_l206_5d7f623191_60
            value_63 = local_t2p_l204_5d2babe075_51
            value_64 = local_t2p_l205_1523613f66_56
            value_65 = local_t2p_l197_205f8a75d2_6
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "entry", True)
            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "options", True)
            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "inject", True)
            value_69 = _Cell(value_68)
            value_70 = local_t2p_l197_205f8a75d2_6
            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "inject", True)
            value_72 = _Cell(value_71)
            value_73 = _Vector([value_69, value_72], 2)
            local_t2p_l207_f203ca8f52_73 = _Cell(value_73)
            value_75 = local_t2p_l207_f203ca8f52_73
            value_76 = value_75
            value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_76, True)
            value_78 = value_77
        else:
            pass
        value_79 = local_t2p_l197_205f8a75d2_6
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "isDisposed", True)
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_80, True)
        value_82 = not (value_81)
        value_83 = value_82
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_86
        else:
            pass
        value_87 = local_t2p_l197_205f8a75d2_6
        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "entry", True)
        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
        value_90 = not (value_89)
        value_91 = value_90
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_92, True)
        if value_93:
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_94
        else:
            pass
        value_95 = local_t2p_l197_205f8a75d2_6
        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "parent", True)
        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "fiber", True)
        local_t2p_l208_22c452a454_97 = value_97
        value_99 = local_t2p_l208_22c452a454_97
        value_100 = value_99.tag
        value_101 = value_100 == 0
        value_102 = value_101
        if not value_101:
            value_103 = local_t2p_l208_22c452a454_97
            value_104 = value_103.tag
            value_105 = value_104 == 1
            value_102 = value_105
        if value_102:
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_106 = value_107
        else:
            value_108 = local_t2p_l208_22c452a454_97
            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "entry", True)
            value_106 = value_109
        value_110 = value_106
        value_111 = local_t2p_l197_205f8a75d2_6
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, "entry", True)
        value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_110, value_112, True)
        value_114 = value_113
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_115, True)
        if value_116:
            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_117
        else:
            pass
        value_118 = local_t2p_l193_447a231ebb_2
        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, "registry", True)
        local_t2p_l209_724b6680cc_119 = value_119
        value_121 = local_t2p_l209_724b6680cc_119
        value_122 = "has"
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
        value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_121, value_123, True)
        local_t2p_l210_0f00f135c2_124 = value_124
        value_126 = local_t2p_l209_724b6680cc_119
        value_127 = local_t2p_l210_0f00f135c2_124
        value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_126, value_127, True)
        local_t2p_l211_804722c2e7_128 = value_128
        value_130 = local_t2p_l211_804722c2e7_128
        value_131 = local_t2p_l209_724b6680cc_119
        value_132 = local_t2p_l210_0f00f135c2_124
        value_133 = local_t2p_l197_205f8a75d2_6
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "runtime", True)
        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_134, "callback", True)
        value_136 = _Cell(value_135)
        value_137 = _Vector([value_136], 1)
        local_t2p_l212_c44a312e45_137 = _Cell(value_137)
        value_139 = local_t2p_l212_c44a312e45_137
        value_140 = value_139
        value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_130, value_131, value_132, value_140, True)
        value_142 = value_141
        value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_142, True)
        value_144 = not (value_143)
        value_145 = value_144
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
        value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_146, True)
        if value_147:
            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_148
        else:
            pass
        value_149 = local_t2p_l197_205f8a75d2_6
        value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_149, "entry", True)
        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "parent", True)
        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "tree", True)
        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "ctx", True)
        value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_153, "fiber", True)
        value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_154, "isDisposed", True)
        value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_155, True)
        if value_156:
            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_157
        else:
            pass
        value_158 = local_t2p_l197_205f8a75d2_6
        value_159 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_158, True)
        local_t2p_l213_82c75efeee_159 = value_159
        value_161 = local_t2p_l198_da5bf2b888_8
        value_162 = local_t2p_l213_82c75efeee_159
        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_162, "entry", True)
        value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_161, value_163, True)
        value_165 = local_t2p_l192_b4c235048b_1
        local_t2p_l214_0cab2ba1c0_165 = value_165
        value_167 = local_t2p_l214_0cab2ba1c0_165
        value_168 = "showLog"
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
        value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_167, value_169, True)
        local_t2p_l215_d22d0faa12_170 = value_170
        value_172 = local_t2p_l214_0cab2ba1c0_165
        value_173 = local_t2p_l215_d22d0faa12_170
        value_174 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_172, value_173, True)
        local_t2p_l216_8c17a7d239_174 = value_174
        value_176 = local_t2p_l216_8c17a7d239_174
        value_177 = local_t2p_l214_0cab2ba1c0_165
        value_178 = local_t2p_l215_d22d0faa12_170
        value_179 = local_t2p_l198_da5bf2b888_8
        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
        value_181 = _Cell(value_180)
        value_182 = "unload"
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
        value_184 = _Cell(value_183)
        value_185 = _Vector([value_181, value_184], 2)
        local_t2p_l217_b4ca42f6f8_185 = _Cell(value_185)
        value_187 = local_t2p_l217_b4ca42f6f8_185
        value_188 = value_187
        value_189 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_176, value_177, value_178, value_188, True)
        value_190 = value_189
        value_191 = local_t2p_l197_205f8a75d2_6
        value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_191, "parent", True)
        value_193 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_192, "fiber", True)
        value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_193, "state", True)
        value_195 = 5.0
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_195,))
        value_197 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_194, value_196, True)
        value_198 = value_197
        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_198,))
        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_199, True)
        if value_200:
            value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_201
        else:
            pass
        value_202 = local_t2p_l198_da5bf2b888_8
        value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202, True)
        value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_203, "parent", True)
        value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_204, "tree", True)
        value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_205, "store", True)
        value_207 = local_t2p_l198_da5bf2b888_8
        value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207, True)
        value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_208, "options", True)
        value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_209, "id", True)
        value_211 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_206, value_210, True)
        value_212 = local_t2p_l198_da5bf2b888_8
        value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212, True)
        value_214 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_211, value_213, True)
        value_215 = not (value_214)
        value_216 = value_215
        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_216,))
        value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_217, True)
        if value_218:
            value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_219
        else:
            pass
        value_220 = local_t2p_l198_da5bf2b888_8
        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220, True)
        value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_221, "disabled", True)
        value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_222, True)
        if value_223:
            value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_224
        else:
            pass
        value_225 = local_t2p_l199_7c77063e68_10
        value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l218_d0778f7314_226 = value_226
        value_228 = local_t2p_l218_d0778f7314_226
        value_229 = local_t2p_l198_da5bf2b888_8
        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
        value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_230, "options", True)
        value_232 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_228, value_231, True)
        value_233 = local_t2p_l218_d0778f7314_226
        value_234 = value_233
        value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_225, value_234, True)
        value_236 = local_t2p_l198_da5bf2b888_8
        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
        value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_237, "options", True)
        local_t2p_l219_02df5149c4_238 = value_238
        value_240 = "disabled"
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
        local_t2p_l220_e44eb8cb0e_241 = value_241
        value_243 = True
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_243,))
        local_t2p_l221_d6c300ab65_244 = value_244
        value_246 = local_t2p_l219_02df5149c4_238
        value_247 = local_t2p_l220_e44eb8cb0e_241
        value_248 = local_t2p_l221_d6c300ab65_244
        value_249 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_246, value_247, value_248, True, True)
        value_250 = local_t2p_l221_d6c300ab65_244
        value_251 = value_250
        value_252 = value_251
        value_253 = local_t2p_l198_da5bf2b888_8
        value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
        value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_254, "parent", True)
        value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_255, "tree", True)
        local_t2p_l222_6f0d581dde_256 = value_256
        value_258 = local_t2p_l222_6f0d581dde_256
        value_259 = "commit"
        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
        value_261 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_258, value_260, True)
        local_t2p_l223_5ab93ccfa9_261 = value_261
        value_263 = local_t2p_l222_6f0d581dde_256
        value_264 = local_t2p_l223_5ab93ccfa9_261
        value_265 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_263, value_264, True)
        local_t2p_l224_cf6aece5de_265 = value_265
        value_267 = local_t2p_l224_cf6aece5de_265
        value_268 = local_t2p_l222_6f0d581dde_256
        value_269 = local_t2p_l223_5ab93ccfa9_261
        value_270 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l225_a8efe57cb0_270 = value_270
        value_272 = local_t2p_l225_a8efe57cb0_270
        value_273 = local_t2p_l198_da5bf2b888_8
        value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273, True)
        value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_274, "options", True)
        value_276 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_275, "id", True)
        value_277 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_272, "id", value_276, True)
        value_278 = local_t2p_l225_a8efe57cb0_270
        value_279 = local_t2p_l198_da5bf2b888_8
        value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279, True)
        value_281 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_280, "parent", True)
        value_282 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_278, "group", value_281, True)
        value_283 = local_t2p_l225_a8efe57cb0_270
        value_284 = local_t2p_l198_da5bf2b888_8
        value_285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_284, True)
        value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_285, "options", True)
        value_287 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_283, "options", value_286, True)
        value_288 = local_t2p_l225_a8efe57cb0_270
        value_289 = local_t2p_l199_7c77063e68_10
        value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289, True)
        value_291 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_288, "legacy", value_290, True)
        value_292 = local_t2p_l225_a8efe57cb0_270
        value_293 = value_292
        value_294 = _Cell(value_293)
        value_295 = _Vector([value_294], 1)
        local_t2p_l226_6c9e9c148d_295 = _Cell(value_295)
        value_297 = local_t2p_l226_6c9e9c148d_295
        value_298 = value_297
        value_299 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_267, value_268, value_269, value_298, True)
        value_300 = value_299
        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_301
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4 = False
def fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, local_t2p_l231_a364d5672e_4, local_t2p_l232_30d45adcf1_5, local_t2p_l233_e0ea624ee3_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4"
    if not _by_value:
        local_t2p_l227_2d4d13c241_0 = local_t2p_l227_2d4d13c241_0._value if not local_t2p_l227_2d4d13c241_0._state else local_t2p_l227_2d4d13c241_0.get()
        local_t2p_l228_6a7fb1bc94_1 = local_t2p_l228_6a7fb1bc94_1._value if not local_t2p_l228_6a7fb1bc94_1._state else local_t2p_l228_6a7fb1bc94_1.get()
        local_t2p_l229_5aaa784563_2 = local_t2p_l229_5aaa784563_2._value if not local_t2p_l229_5aaa784563_2._state else local_t2p_l229_5aaa784563_2.get()
        local_t2p_l230_8e22a7c75d_3 = local_t2p_l230_8e22a7c75d_3._value if not local_t2p_l230_8e22a7c75d_3._state else local_t2p_l230_8e22a7c75d_3.get()
        local_t2p_l231_a364d5672e_4 = local_t2p_l231_a364d5672e_4._value if not local_t2p_l231_a364d5672e_4._state else local_t2p_l231_a364d5672e_4.get()
        local_t2p_l233_e0ea624ee3_6 = local_t2p_l233_e0ea624ee3_6._value if not local_t2p_l233_e0ea624ee3_6._state else local_t2p_l233_e0ea624ee3_6.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4 = True
    try:
        value_8 = local_t2p_l227_2d4d13c241_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l228_6a7fb1bc94_1
        value_11 = local_t2p_l229_5aaa784563_2
        value_12 = local_t2p_l233_e0ea624ee3_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l230_8e22a7c75d_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l231_a364d5672e_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l233_e0ea624ee3_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = fn_vendor_loader_src_index_ts_t2p_fn_5415___105c6bb13f(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73 = False
def fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4, local_t2p_l239_4a1fc9c484_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73"
    if not _by_value:
        local_t2p_l234_99f8724dff_0 = local_t2p_l234_99f8724dff_0._value if not local_t2p_l234_99f8724dff_0._state else local_t2p_l234_99f8724dff_0.get()
        local_t2p_l235_26c22d455c_1 = local_t2p_l235_26c22d455c_1._value if not local_t2p_l235_26c22d455c_1._state else local_t2p_l235_26c22d455c_1.get()
        local_t2p_l236_fe30b3e5b5_2 = local_t2p_l236_fe30b3e5b5_2._value if not local_t2p_l236_fe30b3e5b5_2._state else local_t2p_l236_fe30b3e5b5_2.get()
        local_t2p_l237_c486ecb3d7_3 = local_t2p_l237_c486ecb3d7_3._value if not local_t2p_l237_c486ecb3d7_3._state else local_t2p_l237_c486ecb3d7_3.get()
        local_t2p_l238_82cc8a8f4f_4 = local_t2p_l238_82cc8a8f4f_4._value if not local_t2p_l238_82cc8a8f4f_4._state else local_t2p_l238_82cc8a8f4f_4.get()
        local_t2p_l239_4a1fc9c484_5 = local_t2p_l239_4a1fc9c484_5._value if not local_t2p_l239_4a1fc9c484_5._state else local_t2p_l239_4a1fc9c484_5.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_6cd9b1975144, unit_73e301235121, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_978244ecfe9e, unit_98de00645690, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.vendor.loader.src import internal_8c65d5718f as unit_98de00645690
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73 = True
    try:
        value_7 = local_t2p_l238_82cc8a8f4f_4
        local_t2p_l240_b2de68daa3_7 = value_7
        value_9 = local_t2p_l240_b2de68daa3_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l241_ea025e53d8_13 = value_13
            value_15 = local_t2p_l241_ea025e53d8_13
            value_16 = value_15
            value_12 = value_16
        else:
            value_17 = local_t2p_l240_b2de68daa3_7
            value_12 = value_17
        value_18 = value_12
        local_t2p_l242_b6edf2537f_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", False, True)
        local_t2p_l243_ca8ea9adc4_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sources", False, True)
        local_t2p_l244_a1c0e986e2_22 = value_22
        value_24 = local_t2p_l236_fe30b3e5b5_2
        value_25 = local_t2p_l235_26c22d455c_1
        value_26 = local_t2p_l237_c486ecb3d7_3
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l245_2dbae27358_28 = _Cell(value_28)
        value_30 = local_t2p_l245_2dbae27358_28
        value_31 = value_30
        value_32 = local_t2p_l239_4a1fc9c484_5
        value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_24, value_25, value_31, value_32, True)
        value_34 = local_t2p_l235_26c22d455c_1
        value_35 = local_t2p_l242_b6edf2537f_18
        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_34, "config", value_35, True)
        value_37 = local_t2p_l235_26c22d455c_1
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        if value_39:
            value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
            local_t2p_l246_0cb76d6b74_41 = value_41
            value_43 = local_t2p_l246_0cb76d6b74_41
            value_44 = "parse"
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
            local_t2p_l247_8ba40fafca_46 = value_46
            value_48 = local_t2p_l246_0cb76d6b74_41
            value_49 = local_t2p_l247_8ba40fafca_46
            value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
            local_t2p_l248_babe08786a_50 = value_50
            value_52 = local_t2p_l248_babe08786a_50
            value_53 = local_t2p_l246_0cb76d6b74_41
            value_54 = local_t2p_l247_8ba40fafca_46
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l249_fdaedc4341_57 = _Cell(value_57)
            value_59 = local_t2p_l249_fdaedc4341_57
            value_60 = value_59
            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_60, True)
            value_62 = value_61
            value_40 = value_62
        else:
            value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l250_56655f14ae_63 = value_63
            value_65 = local_t2p_l250_56655f14ae_63
            value_66 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
            local_t2p_l251_ee109d0e5e_66 = value_66
            value_68 = local_t2p_l251_ee109d0e5e_66
            value_69 = "now"
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_68, value_70, True)
            local_t2p_l252_8ef0626be3_71 = value_71
            value_73 = local_t2p_l251_ee109d0e5e_66
            value_74 = local_t2p_l252_8ef0626be3_71
            value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_73, value_74, True)
            local_t2p_l253_976a7ba71d_75 = value_75
            value_77 = local_t2p_l253_976a7ba71d_75
            value_78 = local_t2p_l251_ee109d0e5e_66
            value_79 = local_t2p_l252_8ef0626be3_71
            value_80 = _Vector([], 0)
            local_t2p_l254_9eb1c5a67d_80 = _Cell(value_80)
            value_82 = local_t2p_l254_9eb1c5a67d_80
            value_83 = value_82
            value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_77, value_78, value_79, value_83, True)
            value_85 = value_84
            value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_65, "startTime", value_85, True)
            value_87 = local_t2p_l250_56655f14ae_63
            value_88 = value_87
            value_40 = value_88
        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_37, "envData", value_40, True)
        value_90 = local_t2p_l235_26c22d455c_1
        value_91 = "loader"
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_90, "name", value_92, True)
        value_94 = local_t2p_l235_26c22d455c_1
        value_95 = state.global_vendor_loader_src_internal_ts_t2p_module_10cf879f25
        value_95 = value_95._value if not value_95._state else value_95.get()
        value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_95, "ModuleLoader", "ModuleLoader", True)
        local_t2p_l255_f3b5395029_96 = value_96
        value_98 = local_t2p_l255_f3b5395029_96
        value_99 = "fromInternal"
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
        value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_98, value_100, True)
        local_t2p_l256_f6bd75e590_101 = value_101
        value_103 = local_t2p_l255_f3b5395029_96
        value_104 = local_t2p_l256_f6bd75e590_101
        value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_103, value_104, True)
        local_t2p_l257_5f50f1db47_105 = value_105
        value_107 = local_t2p_l257_5f50f1db47_105
        value_108 = local_t2p_l255_f3b5395029_96
        value_109 = local_t2p_l256_f6bd75e590_101
        value_110 = _Vector([], 0)
        local_t2p_l258_e93f55970c_110 = _Cell(value_110)
        value_112 = local_t2p_l258_e93f55970c_110
        value_113 = value_112
        value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_107, value_108, value_109, value_113, True)
        value_115 = value_114
        value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_94, "internal", value_115, True)
        value_117 = local_t2p_l235_26c22d455c_1
        value_118 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l259_a965fa378c_118 = value_118
        value_120 = local_t2p_l259_a965fa378c_118
        value_121 = "create"
        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
        value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_120, value_122, True)
        local_t2p_l260_14554628c3_123 = value_123
        value_125 = local_t2p_l259_a965fa378c_118
        value_126 = local_t2p_l260_14554628c3_123
        value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_125, value_126, True)
        local_t2p_l261_2cf8e99793_127 = value_127
        value_129 = local_t2p_l261_2cf8e99793_127
        value_130 = local_t2p_l259_a965fa378c_118
        value_131 = local_t2p_l260_14554628c3_123
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_133 = _Cell(value_132)
        value_134 = _Vector([value_133], 1)
        local_t2p_l262_1a84a42345_134 = _Cell(value_134)
        value_136 = local_t2p_l262_1a84a42345_134
        value_137 = value_136
        value_138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_129, value_130, value_131, value_137, True)
        value_139 = value_138
        value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_117, "builtins", value_139, True)
        value_141 = local_t2p_l242_b6edf2537f_18
        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_141, "baseUrl", True)
        value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_142, True)
        if value_143:
            value_144 = local_t2p_l235_26c22d455c_1
            value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "ctx", True)
            local_t2p_l263_8a9df07565_145 = value_145
            value_147 = "baseUrl"
            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
            local_t2p_l264_f5e4a8caf5_148 = value_148
            value_150 = local_t2p_l242_b6edf2537f_18
            value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "baseUrl", True)
            local_t2p_l265_b22032509d_151 = value_151
            value_153 = local_t2p_l263_8a9df07565_145
            value_154 = local_t2p_l264_f5e4a8caf5_148
            value_155 = local_t2p_l265_b22032509d_151
            value_156 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_153, value_154, value_155, True, True)
            value_157 = local_t2p_l265_b22032509d_151
            value_158 = value_157
            value_159 = value_158
        else:
            pass
        value_160 = local_t2p_l243_ca8ea9adc4_20
        value_161 = local_t2p_l235_26c22d455c_1
        value_162 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_160, value_161, True)
        value_163 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_163 = value_163._value if not value_163._state else value_163.get()
        value_164 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_163, "defineProperty", "defineProperty", True)
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_166 = local_t2p_l235_26c22d455c_1
        value_167 = _Cell(value_166)
        value_168 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_168 = value_168._value if not value_168._state else value_168.get()
        value_169 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_168, "Service", "Service", True)
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_169, "tracker", True)
        value_171 = _Cell(value_170)
        value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l266_fee92970db_172 = value_172
        value_174 = local_t2p_l266_fee92970db_172
        value_175 = "loader"
        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
        value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_174, "associate", value_176, True)
        value_178 = local_t2p_l266_fee92970db_172
        value_179 = "ctx"
        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
        value_181 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_178, "property", value_180, True)
        value_182 = local_t2p_l266_fee92970db_172
        value_183 = True
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
        value_185 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_182, "noShadow", value_184, True)
        value_186 = local_t2p_l266_fee92970db_172
        value_187 = value_186
        value_188 = _Cell(value_187)
        value_189 = _Vector([value_167, value_171, value_188], 3)
        local_t2p_l267_652bd99482_189 = _Cell(value_189)
        value_191 = local_t2p_l267_652bd99482_189
        value_192 = value_191
        value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_164, value_165, value_192, "defineProperty", True, True)
        value_194 = local_t2p_l237_c486ecb3d7_3
        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_194, "reflect", True)
        local_t2p_l268_7121389634_195 = value_195
        value_197 = local_t2p_l268_7121389634_195
        value_198 = "provide"
        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
        value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_197, value_199, True)
        local_t2p_l269_2fffba3d24_200 = value_200
        value_202 = local_t2p_l268_7121389634_195
        value_203 = local_t2p_l269_2fffba3d24_200
        value_204 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_202, value_203, True)
        local_t2p_l270_e75ef8568a_204 = value_204
        value_206 = local_t2p_l270_e75ef8568a_204
        value_207 = local_t2p_l268_7121389634_195
        value_208 = local_t2p_l269_2fffba3d24_200
        value_209 = "loader"
        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
        value_211 = _Cell(value_210)
        value_212 = local_t2p_l235_26c22d455c_1
        value_213 = _Cell(value_212)
        value_214 = local_t2p_l235_26c22d455c_1
        value_215 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_215 = value_215._value if not value_215._state else value_215.get()
        value_216 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_215, "Service", "Service", True)
        value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_216, "check", True)
        value_218 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_214, value_217, True)
        value_219 = _Cell(value_218)
        value_220 = _Vector([value_211, value_213, value_219], 3)
        local_t2p_l271_bf8de92c10_220 = _Cell(value_220)
        value_222 = local_t2p_l271_bf8de92c10_220
        value_223 = value_222
        value_224 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_206, value_207, value_208, value_223, True)
        value_225 = value_224
        value_226 = local_t2p_l244_a1c0e986e2_22
        value_227 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakMap", True, True)
        value_228 = _Vector([], 0)
        local_t2p_l272_de3e04135b_228 = _Cell(value_228)
        value_230 = local_t2p_l272_de3e04135b_228
        value_231 = value_230
        value_232 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_227, value_231, True)
        value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_232, True)
        value_234 = local_t2p_l237_c486ecb3d7_3
        local_t2p_l273_599ca134c8_234 = value_234
        value_236 = local_t2p_l273_599ca134c8_234
        value_237 = "on"
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
        value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_236, value_238, True)
        local_t2p_l274_814c01004e_239 = value_239
        value_241 = local_t2p_l273_599ca134c8_234
        value_242 = local_t2p_l274_814c01004e_239
        value_243 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_241, value_242, True)
        local_t2p_l275_13f950b6f8_243 = value_243
        value_245 = local_t2p_l275_13f950b6f8_243
        value_246 = local_t2p_l273_599ca134c8_234
        value_247 = local_t2p_l274_814c01004e_239
        value_248 = "internal/config"
        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
        value_250 = _Cell(value_249)
        value_251 = local_t2p_l234_99f8724dff_0
        value_252 = _Cell(value_251)
        value_253 = local_t2p_l244_a1c0e986e2_22
        value_254 = _Cell(value_253)
        def value_255(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_256 = capture0._value if not capture0._state else capture0.get()
                value_257 = _Cell(value_256)
                value_258 = capture1._value if not capture1._state else capture1.get()
                value_259 = _Cell(value_258)
                return value_255(value_257, value_259)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_3777_38bd7da9bc), (state, capture0, capture1,))
        value_260 = value_255(value_252, value_254)
        value_261 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_260, True)
        value_262 = _Cell(value_261)
        value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l276_55f02fefb6_263 = value_263
        value_265 = local_t2p_l276_55f02fefb6_263
        value_266 = True
        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_266,))
        value_268 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_265, "prepend", value_267, True)
        value_269 = local_t2p_l276_55f02fefb6_263
        value_270 = value_269
        value_271 = _Cell(value_270)
        value_272 = _Vector([value_250, value_262, value_271], 3)
        local_t2p_l277_0aa4415d08_272 = _Cell(value_272)
        value_274 = local_t2p_l277_0aa4415d08_272
        value_275 = value_274
        value_276 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_245, value_246, value_247, value_275, True)
        value_277 = value_276
        value_278 = local_t2p_l237_c486ecb3d7_3
        local_t2p_l278_ed361bf816_278 = value_278
        value_280 = local_t2p_l278_ed361bf816_278
        value_281 = "on"
        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
        value_283 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_280, value_282, True)
        local_t2p_l279_6d31a1df08_283 = value_283
        value_285 = local_t2p_l278_ed361bf816_278
        value_286 = local_t2p_l279_6d31a1df08_283
        value_287 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_285, value_286, True)
        local_t2p_l280_ccb2842d97_287 = value_287
        value_289 = local_t2p_l280_ccb2842d97_287
        value_290 = local_t2p_l278_ed361bf816_278
        value_291 = local_t2p_l279_6d31a1df08_283
        value_292 = "internal/config"
        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
        value_294 = _Cell(value_293)
        value_295 = local_t2p_l234_99f8724dff_0
        value_296 = _Cell(value_295)
        value_297 = local_t2p_l244_a1c0e986e2_22
        value_298 = _Cell(value_297)
        def value_299(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_300 = capture0._value if not capture0._state else capture0.get()
                value_301 = _Cell(value_300)
                value_302 = capture1._value if not capture1._state else capture1.get()
                value_303 = _Cell(value_302)
                return value_299(value_301, value_303)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_4324_292bbe6e72), (state, capture0, capture1,))
        value_304 = value_299(value_296, value_298)
        value_305 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_304, True)
        value_306 = _Cell(value_305)
        value_307 = _Vector([value_294, value_306], 2)
        local_t2p_l281_864fd093f5_307 = _Cell(value_307)
        value_309 = local_t2p_l281_864fd093f5_307
        value_310 = value_309
        value_311 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_289, value_290, value_291, value_310, True)
        value_312 = value_311
        value_313 = local_t2p_l237_c486ecb3d7_3
        local_t2p_l282_eccd916f33_313 = value_313
        value_315 = local_t2p_l282_eccd916f33_313
        value_316 = "on"
        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
        value_318 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_315, value_317, True)
        local_t2p_l283_a60f7df81f_318 = value_318
        value_320 = local_t2p_l282_eccd916f33_313
        value_321 = local_t2p_l283_a60f7df81f_318
        value_322 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_320, value_321, True)
        local_t2p_l284_dfa7d30a39_322 = value_322
        value_324 = local_t2p_l284_dfa7d30a39_322
        value_325 = local_t2p_l282_eccd916f33_313
        value_326 = local_t2p_l283_a60f7df81f_318
        value_327 = "internal/commit"
        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
        value_329 = _Cell(value_328)
        value_330 = local_t2p_l234_99f8724dff_0
        value_331 = _Cell(value_330)
        def value_332(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_333 = capture0._value if not capture0._state else capture0.get()
                value_334 = _Cell(value_333)
                return value_332(value_334)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_4712_890a335ad0), (state, capture0,))
        value_335 = value_332(value_331)
        value_336 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_335, True)
        value_337 = _Cell(value_336)
        value_338 = _Vector([value_329, value_337], 2)
        local_t2p_l285_2425caa580_338 = _Cell(value_338)
        value_340 = local_t2p_l285_2425caa580_338
        value_341 = value_340
        value_342 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_324, value_325, value_326, value_341, True)
        value_343 = value_342
        value_344 = local_t2p_l237_c486ecb3d7_3
        local_t2p_l286_8dc26dbca8_344 = value_344
        value_346 = local_t2p_l286_8dc26dbca8_344
        value_347 = "on"
        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
        value_349 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_346, value_348, True)
        local_t2p_l287_01dde00aec_349 = value_349
        value_351 = local_t2p_l286_8dc26dbca8_344
        value_352 = local_t2p_l287_01dde00aec_349
        value_353 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_351, value_352, True)
        local_t2p_l288_8122bdc4d3_353 = value_353
        value_355 = local_t2p_l288_8122bdc4d3_353
        value_356 = local_t2p_l286_8dc26dbca8_344
        value_357 = local_t2p_l287_01dde00aec_349
        value_358 = "internal/update"
        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_358,))
        value_360 = _Cell(value_359)
        value_361 = local_t2p_l234_99f8724dff_0
        value_362 = _Cell(value_361)
        value_363 = local_t2p_l243_ca8ea9adc4_20
        value_364 = _Cell(value_363)
        def value_365(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_366 = capture0._value if not capture0._state else capture0.get()
                value_367 = _Cell(value_366)
                value_368 = capture1._value if not capture1._state else capture1.get()
                value_369 = _Cell(value_368)
                return value_365(value_367, value_369)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_5192_a236091f3e), (state, capture0, capture1,))
        value_370 = value_365(value_362, value_364)
        value_371 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", True, True, value_370, True)
        value_372 = _Cell(value_371)
        value_373 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l289_4cb4af9464_373 = value_373
        value_375 = local_t2p_l289_4cb4af9464_373
        value_376 = True
        value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_376,))
        value_378 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_375, "global", value_377, True)
        value_379 = local_t2p_l289_4cb4af9464_373
        value_380 = value_379
        value_381 = _Cell(value_380)
        value_382 = _Vector([value_360, value_372, value_381], 3)
        local_t2p_l290_3751000242_382 = _Cell(value_382)
        value_384 = local_t2p_l290_3751000242_382
        value_385 = value_384
        value_386 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_355, value_356, value_357, value_385, True)
        value_387 = value_386
        value_388 = local_t2p_l237_c486ecb3d7_3
        local_t2p_l291_5809a249c8_388 = value_388
        value_390 = local_t2p_l291_5809a249c8_388
        value_391 = "on"
        value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
        value_393 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_390, value_392, True)
        local_t2p_l292_88a9b18506_393 = value_393
        value_395 = local_t2p_l291_5809a249c8_388
        value_396 = local_t2p_l292_88a9b18506_393
        value_397 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_395, value_396, True)
        local_t2p_l293_f687b2b006_397 = value_397
        value_399 = local_t2p_l293_f687b2b006_397
        value_400 = local_t2p_l291_5809a249c8_388
        value_401 = local_t2p_l292_88a9b18506_393
        value_402 = "internal/plugin"
        value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
        value_404 = _Cell(value_403)
        value_405 = local_t2p_l234_99f8724dff_0
        value_406 = _Cell(value_405)
        value_407 = local_t2p_l235_26c22d455c_1
        value_408 = _Cell(value_407)
        value_409 = local_t2p_l237_c486ecb3d7_3
        value_410 = _Cell(value_409)
        def value_411(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_412 = capture0._value if not capture0._state else capture0.get()
                value_413 = _Cell(value_412)
                value_414 = capture1._value if not capture1._state else capture1.get()
                value_415 = _storage._copy_e18b50ad06c684(value_414, True)
                value_416 = _Cell(value_415)
                value_417 = capture2._value if not capture2._state else capture2.get()
                value_418 = _storage._copy_e18b50ad06c684(value_417, True)
                value_419 = _Cell(value_418)
                return value_411(value_413, value_416, value_419)
            return _Function(fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_call_5415_bdd171edd4), (state, capture0, capture1, capture2,))
        value_420 = value_411(value_406, value_408, value_410)
        value_421 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_420, True)
        value_422 = _Cell(value_421)
        value_423 = _Vector([value_404, value_422], 2)
        local_t2p_l294_45012bf809_423 = _Cell(value_423)
        value_425 = local_t2p_l294_45012bf809_423
        value_426 = value_425
        value_427 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_399, value_400, value_401, value_426, True)
        value_428 = value_427
        value_429 = local_t2p_l237_c486ecb3d7_3
        local_t2p_l295_2000fa4f39_429 = value_429
        value_431 = local_t2p_l295_2000fa4f39_429
        value_432 = "use"
        value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
        value_434 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_431, value_433, True)
        local_t2p_l296_e9b6d1fa5b_434 = value_434
        value_436 = local_t2p_l295_2000fa4f39_429
        value_437 = local_t2p_l296_e9b6d1fa5b_434
        value_438 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_436, value_437, True)
        local_t2p_l297_2848b409cc_438 = value_438
        value_440 = local_t2p_l297_2848b409cc_438
        value_441 = local_t2p_l295_2000fa4f39_429
        value_442 = local_t2p_l296_e9b6d1fa5b_434
        value_443 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_443 = value_443._value if not value_443._state else value_443.get()
        value_444 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_443, "default", "isolate", True)
        value_445 = _Cell(value_444)
        value_446 = _Vector([value_445], 1)
        local_t2p_l298_485020c907_446 = _Cell(value_446)
        value_448 = local_t2p_l298_485020c907_446
        value_449 = value_448
        value_450 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_440, value_441, value_442, value_449, True)
        value_451 = value_450
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217 = False
def fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217(state, local_t2p_l299_75376850f1_0, local_t2p_l300_5837fcac6d_1, local_t2p_l301_ffbfeb1fe0_2, local_t2p_l302_10e8864d93_3, local_t2p_l303_3e82642130_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217"
    if not _by_value:
        local_t2p_l299_75376850f1_0 = local_t2p_l299_75376850f1_0._value if not local_t2p_l299_75376850f1_0._state else local_t2p_l299_75376850f1_0.get()
        local_t2p_l300_5837fcac6d_1 = local_t2p_l300_5837fcac6d_1._value if not local_t2p_l300_5837fcac6d_1._state else local_t2p_l300_5837fcac6d_1.get()
        local_t2p_l301_ffbfeb1fe0_2 = local_t2p_l301_ffbfeb1fe0_2._value if not local_t2p_l301_ffbfeb1fe0_2._state else local_t2p_l301_ffbfeb1fe0_2.get()
        local_t2p_l302_10e8864d93_3 = local_t2p_l302_10e8864d93_3._value if not local_t2p_l302_10e8864d93_3._state else local_t2p_l302_10e8864d93_3.get()
        local_t2p_l303_3e82642130_4 = local_t2p_l303_3e82642130_4._value if not local_t2p_l303_3e82642130_4._state else local_t2p_l303_3e82642130_4.get()
    global _linked_fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_index_ts_t2p_construct_ccad8ab217 = True
    try:
        value_6 = local_t2p_l299_75376850f1_0
        value_7 = local_t2p_l301_ffbfeb1fe0_2
        value_8 = local_t2p_l300_5837fcac6d_1
        value_9 = local_t2p_l302_10e8864d93_3
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        value_11 = local_t2p_l302_10e8864d93_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        value_13 = local_t2p_l303_3e82642130_4
        value_14 = fn_vendor_loader_src_index_ts_t2p_ctor_2731_b3524f7e73(state, value_6, value_7, value_8, value_10, value_12, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_loader_src_index_ts_t2p_module_re_07999ba453(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_07999ba453"
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_export_ve_ac35e3d603"
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_index_ts_Loader_2737___21c8043d1d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_default_e_3fca6291cd"
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_index_ts_t2p_default_e_dda9349721
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_index_ts__initializati_86e4e4160f = False
def fn_vendor_loader_src_index_ts__initializati_86e4e4160f(state) -> None:
    "Generated function: fn_vendor_loader_src_index_ts__initializati_86e4e4160f"
    global _linked_fn_vendor_loader_src_index_ts__initializati_86e4e4160f, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts__initializati_86e4e4160f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts__initializati_86e4e4160f = True
    try:
        value_1 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_de_3889f55869), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_bo_5e92b24bdf), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_ex_6a8b259387), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca, invoke, clone, state._function_code(fn_vendor_loader_src_index_ts_t2p_module_im_f50b72bbca), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_loader_src_index_ts_t2p_module_re_416afaca93
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/loader/src/index.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f = False
def fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f(state):
    "Generated function: fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f"
    global _linked_fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_Loader_2737___984aa92f3f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Loader", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b = False
def fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b"
    global _linked_fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_default_e_3179eeda8b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "default", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f = False
def fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f(state):
    "Generated function: fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f"
    global _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_index_ts_t2p_module_re_e98f77011f = True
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

def fn_vendor_loader_src_index_ts__initializati_b1b1764ea5(state) -> None:
    "Generated function: fn_vendor_loader_src_index_ts__initializati_b1b1764ea5"
    try:
        value_1 = fn_vendor_loader_src_index_ts__initializati_86e4e4160f(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
