# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_getPropertyDe_2a925cc559 = False
def fn_vendor_cordis_src_utils_ts_getPropertyDe_2a925cc559(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, local_t2p_l48_6e13c3f6c3_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_getPropertyDe_2a925cc559"
    if not _by_value:
        local_t2p_l47_e24738c294_3 = local_t2p_l47_e24738c294_3._value if not local_t2p_l47_e24738c294_3._state else local_t2p_l47_e24738c294_3.get()
        local_t2p_l48_6e13c3f6c3_4 = local_t2p_l48_6e13c3f6c3_4._value if not local_t2p_l48_6e13c3f6c3_4._state else local_t2p_l48_6e13c3f6c3_4.get()
    global _linked_fn_vendor_cordis_src_utils_ts_getPropertyDe_2a925cc559, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_getPropertyDe_2a925cc559:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_getPropertyDe_2a925cc559 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proto", True, True)
        local_t2p_l49_dfa465f779_6 = value_6
        value_8 = local_t2p_l49_dfa465f779_6
        value_9 = local_t2p_l47_e24738c294_3
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        while True:
            value_11 = local_t2p_l49_dfa465f779_6
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
                local_t2p_l50_a93244f920_15 = value_15
                value_17 = local_t2p_l50_a93244f920_15
                value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                local_t2p_l51_495981ac44_18 = value_18
                value_20 = local_t2p_l51_495981ac44_18
                value_21 = "getOwnPropertyDescriptor"
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
                local_t2p_l52_4223434bf1_23 = value_23
                value_25 = local_t2p_l51_495981ac44_18
                value_26 = local_t2p_l52_4223434bf1_23
                value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
                local_t2p_l53_5fc9cb59f5_27 = value_27
                value_29 = local_t2p_l53_5fc9cb59f5_27
                value_30 = local_t2p_l51_495981ac44_18
                value_31 = local_t2p_l52_4223434bf1_23
                value_32 = local_t2p_l49_dfa465f779_6
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
                value_34 = _Cell(value_33)
                value_35 = local_t2p_l48_6e13c3f6c3_4
                value_36 = _Cell(value_35)
                value_37 = _Vector([value_34, value_36], 2)
                local_t2p_l54_0591951947_37 = _Cell(value_37)
                value_39 = local_t2p_l54_0591951947_37
                value_40 = value_39
                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_40, True)
                value_42 = value_41
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_42, True)
                value_44 = local_t2p_l50_a93244f920_15
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
                if value_46:
                    value_47 = local_t2p_l50_a93244f920_15
                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
                    return value_48
                else:
                    pass
                value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l55_88de113ff7_49 = value_49
                value_51 = local_t2p_l55_88de113ff7_49
                value_52 = "getPrototypeOf"
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
                local_t2p_l56_3eec12e389_54 = value_54
                value_56 = local_t2p_l55_88de113ff7_49
                value_57 = local_t2p_l56_3eec12e389_54
                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
                local_t2p_l57_b6d032597d_58 = value_58
                value_60 = local_t2p_l57_b6d032597d_58
                value_61 = local_t2p_l55_88de113ff7_49
                value_62 = local_t2p_l56_3eec12e389_54
                value_63 = local_t2p_l49_dfa465f779_6
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
                value_65 = _Cell(value_64)
                value_66 = _Vector([value_65], 1)
                local_t2p_l58_6c79e4146d_66 = _Cell(value_66)
                value_68 = local_t2p_l58_6c79e4146d_66
                value_69 = value_68
                value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_69, True)
                value_71 = value_70
                local_t2p_l59_1390630493_71 = value_71
                value_73 = local_t2p_l49_dfa465f779_6
                value_74 = local_t2p_l59_1390630493_71
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_73, value_74, True)
                value_76 = local_t2p_l59_1390630493_71
                value_77 = value_76
                value_78 = value_77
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
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_79
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_createShadowM_85934050e6 = False
def fn_vendor_cordis_src_utils_ts_createShadowM_85934050e6(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3, local_t2p_l121_e79894b9e9_4, local_t2p_l122_6062ad4e09_5, local_t2p_l123_b768544202_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_createShadowM_85934050e6"
    if not _by_value:
        local_t2p_l120_83e9545801_3 = local_t2p_l120_83e9545801_3._value if not local_t2p_l120_83e9545801_3._state else local_t2p_l120_83e9545801_3.get()
        local_t2p_l121_e79894b9e9_4 = local_t2p_l121_e79894b9e9_4._value if not local_t2p_l121_e79894b9e9_4._state else local_t2p_l121_e79894b9e9_4.get()
        local_t2p_l122_6062ad4e09_5 = local_t2p_l122_6062ad4e09_5._value if not local_t2p_l122_6062ad4e09_5._state else local_t2p_l122_6062ad4e09_5.get()
        local_t2p_l123_b768544202_6 = local_t2p_l123_b768544202_6._value if not local_t2p_l123_b768544202_6._state else local_t2p_l123_b768544202_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_createShadowM_85934050e6, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ada3219970d7, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_createShadowM_85934050e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_a as unit_ada3219970d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_createShadowM_85934050e6 = True
    try:
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Proxy", True, True)
        value_9 = local_t2p_l121_e79894b9e9_4
        value_10 = _Cell(value_9)
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l124_90f030d837_11 = value_11
        value_13 = local_t2p_l124_90f030d837_11
        value_14 = local_t2p_l120_83e9545801_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l122_6062ad4e09_5
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l123_b768544202_6
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_20(value_23, value_26, value_29)
            return _Function(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2, invoke, clone, state._function_code(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_5803_4d9c7121a2), (state, capture0, capture1, capture2,))
        value_30 = value_20(value_15, value_17, value_19)
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "apply", 3.0, "", False, True, value_30, True)
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "apply", value_31, True)
        value_33 = local_t2p_l124_90f030d837_11
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_10, value_35], 2)
        local_t2p_l125_dfc203f750_36 = _Cell(value_36)
        value_38 = local_t2p_l125_dfc203f750_36
        value_39 = value_38
        value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_39, True)
        return value_40
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_ev_7b0e27496c = False
def fn_vendor_cordis_src_utils_ts_t2p_module_ev_7b0e27496c(state) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_ev_7b0e27496c"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ev_7b0e27496c, unit_5b13a77dc822, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ev_7b0e27496c:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ev_7b0e27496c = True
    try:
        value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85(state, local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, local_t2p_l469_aa49a37ac2_2, local_t2p_l470_0dc2b312c2_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85"
    if not _by_value:
        local_t2p_l467_77efe3b9a4_0 = local_t2p_l467_77efe3b9a4_0._value if not local_t2p_l467_77efe3b9a4_0._state else local_t2p_l467_77efe3b9a4_0.get()
        local_t2p_l468_2160f67ed6_1 = local_t2p_l468_2160f67ed6_1._value if not local_t2p_l468_2160f67ed6_1._state else local_t2p_l468_2160f67ed6_1.get()
        local_t2p_l470_0dc2b312c2_3 = local_t2p_l470_0dc2b312c2_3._value if not local_t2p_l470_0dc2b312c2_3._state else local_t2p_l470_0dc2b312c2_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85, unit_2f7f16dcf2c4, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85 = True
    try:
        value_5 = local_t2p_l468_2160f67ed6_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l470_0dc2b312c2_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l467_77efe3b9a4_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l470_0dc2b312c2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l470_0dc2b312c2_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5, unit_73e301235121, unit_d0abf5c1cfe2
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8, invoke, clone, state._function_code(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_5b2a645ba8), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:4220", "getTraceable", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
