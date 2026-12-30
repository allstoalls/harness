# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_getTraceable__2eb7423f14 = False
def fn_vendor_cordis_src_utils_ts_getTraceable__2eb7423f14(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, local_t2p_l64_adcd6ff785_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_getTraceable__2eb7423f14"
    if not _by_value:
        local_t2p_l63_db453540ac_3 = local_t2p_l63_db453540ac_3._value if not local_t2p_l63_db453540ac_3._state else local_t2p_l63_db453540ac_3.get()
        local_t2p_l64_adcd6ff785_4 = local_t2p_l64_adcd6ff785_4._value if not local_t2p_l64_adcd6ff785_4._state else local_t2p_l64_adcd6ff785_4.get()
    global _linked_fn_vendor_cordis_src_utils_ts_getTraceable__2eb7423f14, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5b26a7a07153, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f0446fde00dd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_getTraceable__2eb7423f14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_getTraceable__2eb7423f14 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tracker", False, True)
        local_t2p_l65_f9c133897b_6 = value_6
        def value_8():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_8()
            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d), (state, ))
        value_9 = value_8()
        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:3682", "isObject", 1.0, "", True, True, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l64_adcd6ff785_4
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l66_5e235f308e_14 = _Cell(value_14)
        value_16 = local_t2p_l66_5e235f308e_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_17, "isObject", True, True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        value_20 = not (value_19)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = local_t2p_l64_adcd6ff785_4
            return value_24
        else:
            pass
        value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l67_c324e1f797_25 = value_25
        value_27 = local_t2p_l67_c324e1f797_25
        value_28 = "hasOwn"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l68_7c1e8a52bd_30 = value_30
        value_32 = local_t2p_l67_c324e1f797_25
        value_33 = local_t2p_l68_7c1e8a52bd_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l69_b7c6e616fa_34 = value_34
        value_36 = local_t2p_l69_b7c6e616fa_34
        value_37 = local_t2p_l67_c324e1f797_25
        value_38 = local_t2p_l68_7c1e8a52bd_30
        value_39 = local_t2p_l64_adcd6ff785_4
        value_40 = _Cell(value_39)
        value_41 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_41, "symbols", True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "shadow", True)
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_40, value_44], 2)
        local_t2p_l70_df915044d4_45 = _Cell(value_45)
        value_47 = local_t2p_l70_df915044d4_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_48, True)
        value_50 = value_49
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
        if value_51:
            value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l71_410ee583b3_52 = value_52
            value_54 = local_t2p_l71_410ee583b3_52
            value_55 = "getPrototypeOf"
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
            value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_54, value_56, True)
            local_t2p_l72_8a8b358134_57 = value_57
            value_59 = local_t2p_l71_410ee583b3_52
            value_60 = local_t2p_l72_8a8b358134_57
            value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_59, value_60, True)
            local_t2p_l73_0c46b7f83c_61 = value_61
            value_63 = local_t2p_l73_0c46b7f83c_61
            value_64 = local_t2p_l71_410ee583b3_52
            value_65 = local_t2p_l72_8a8b358134_57
            value_66 = local_t2p_l64_adcd6ff785_4
            value_67 = _Cell(value_66)
            value_68 = _Vector([value_67], 1)
            local_t2p_l74_dfd2936577_68 = _Cell(value_68)
            value_70 = local_t2p_l74_dfd2936577_68
            value_71 = value_70
            value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_63, value_64, value_65, value_71, True)
            value_73 = value_72
            return value_73
        else:
            pass
        value_74 = local_t2p_l65_f9c133897b_6
        value_75 = local_t2p_l64_adcd6ff785_4
        value_76 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_76 = value_76._value if not value_76._state else value_76.get()
        value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_76, "symbols", True)
        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "tracker", True)
        value_79 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_75, value_78, True)
        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_79, True)
        value_81 = local_t2p_l65_f9c133897b_6
        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
        value_84 = not (value_83)
        value_85 = value_84
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_85,))
        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_86, True)
        if value_87:
            value_88 = local_t2p_l64_adcd6ff785_4
            return value_88
        else:
            pass
        def value_89():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_89()
            return _Function(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce, invoke, clone, state._function_code(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce), (state, ))
        value_90 = value_89()
        value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:6178", "createTraceable", 3.0, "", True, True, value_90, True)
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_93 = local_t2p_l63_db453540ac_3
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l64_adcd6ff785_4
        value_96 = _Cell(value_95)
        value_97 = local_t2p_l65_f9c133897b_6
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = _Cell(value_98)
        value_100 = _Vector([value_94, value_96, value_99], 3)
        local_t2p_l75_8904cfc5f1_100 = _Cell(value_100)
        value_102 = local_t2p_l75_8904cfc5f1_100
        value_103 = value_102
        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_91, value_92, value_103, "createTraceable", True, True)
        return value_104
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_105
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_withProps_461_59dcffa41a = False
def fn_vendor_cordis_src_utils_ts_withProps_461_59dcffa41a(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_withProps_461_59dcffa41a"
    if not _by_value:
        local_t2p_l79_e582939d8a_3 = local_t2p_l79_e582939d8a_3._value if not local_t2p_l79_e582939d8a_3._state else local_t2p_l79_e582939d8a_3.get()
        local_t2p_l80_57d75c6e32_4 = local_t2p_l80_57d75c6e32_4._value if not local_t2p_l80_57d75c6e32_4._state else local_t2p_l80_57d75c6e32_4.get()
    global _linked_fn_vendor_cordis_src_utils_ts_withProps_461_59dcffa41a, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ada3219970d7, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_withProps_461_59dcffa41a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_a as unit_ada3219970d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_withProps_461_59dcffa41a = True
    try:
        value_6 = local_t2p_l80_57d75c6e32_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l79_e582939d8a_3
            return value_12
        else:
            pass
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Proxy", True, True)
        value_14 = local_t2p_l79_e582939d8a_3
        value_15 = _Cell(value_14)
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l81_ac80d6242e_16 = value_16
        value_18 = local_t2p_l81_ac80d6242e_16
        value_19 = local_t2p_l80_57d75c6e32_4
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                return value_21(value_24)
            return _Function(fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d), (state, capture0,))
        value_25 = value_21(value_20)
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 3.0, "", False, True, value_25, True)
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "get", value_26, True)
        value_28 = local_t2p_l81_ac80d6242e_16
        value_29 = local_t2p_l80_57d75c6e32_4
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                value_34 = _Cell(value_33)
                return value_31(value_34)
            return _Function(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf, invoke, clone, state._function_code(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_4901_e6ca7b2bbf), (state, capture0,))
        value_35 = value_31(value_30)
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 4.0, "", False, True, value_35, True)
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "set", value_36, True)
        value_38 = local_t2p_l81_ac80d6242e_16
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_15, value_40], 2)
        local_t2p_l82_620cd159b2_41 = _Cell(value_41)
        value_43 = local_t2p_l82_620cd159b2_41
        value_44 = value_43
        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_13, value_44, True)
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_withProp_5118_ef74050f25 = False
def fn_vendor_cordis_src_utils_ts_withProp_5118_ef74050f25(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, local_t2p_l87_b8501ed3b0_4, local_t2p_l88_53a4f681e3_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_withProp_5118_ef74050f25"
    if not _by_value:
        local_t2p_l86_e42fdd540d_3 = local_t2p_l86_e42fdd540d_3._value if not local_t2p_l86_e42fdd540d_3._state else local_t2p_l86_e42fdd540d_3.get()
        local_t2p_l87_b8501ed3b0_4 = local_t2p_l87_b8501ed3b0_4._value if not local_t2p_l87_b8501ed3b0_4._state else local_t2p_l87_b8501ed3b0_4.get()
        local_t2p_l88_53a4f681e3_5 = local_t2p_l88_53a4f681e3_5._value if not local_t2p_l88_53a4f681e3_5._state else local_t2p_l88_53a4f681e3_5.get()
    global _linked_fn_vendor_cordis_src_utils_ts_withProp_5118_ef74050f25, unit_232313f05355, unit_51fda80c043a, unit_647b88bc90c4, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_withProp_5118_ef74050f25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_withProp_5118_ef74050f25 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:4610", "withProps", 2.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l86_e42fdd540d_3
        value_12 = _Cell(value_11)
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l89_8ab40717a2_13 = value_13
        value_15 = local_t2p_l89_8ab40717a2_13
        value_16 = "defineProperty"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l90_7eadb0def4_18 = value_18
        value_20 = local_t2p_l89_8ab40717a2_13
        value_21 = local_t2p_l90_7eadb0def4_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l91_73f9084c56_22 = value_22
        value_24 = local_t2p_l91_73f9084c56_22
        value_25 = local_t2p_l89_8ab40717a2_13
        value_26 = local_t2p_l90_7eadb0def4_18
        value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l92_887e886a3b_27 = value_27
        value_29 = local_t2p_l92_887e886a3b_27
        value_30 = "create"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l93_bae8f70828_32 = value_32
        value_34 = local_t2p_l92_887e886a3b_27
        value_35 = local_t2p_l93_bae8f70828_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l94_457d2acd90_36 = value_36
        value_38 = local_t2p_l94_457d2acd90_36
        value_39 = local_t2p_l92_887e886a3b_27
        value_40 = local_t2p_l93_bae8f70828_32
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l95_83189293b8_43 = _Cell(value_43)
        value_45 = local_t2p_l95_83189293b8_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l87_b8501ed3b0_4
        value_51 = _Cell(value_50)
        value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l96_15cb31a92e_52 = value_52
        value_54 = local_t2p_l96_15cb31a92e_52
        value_55 = local_t2p_l88_53a4f681e3_5
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_54, "value", value_55, True)
        value_57 = local_t2p_l96_15cb31a92e_52
        value_58 = False
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "writable", value_59, True)
        value_61 = local_t2p_l96_15cb31a92e_52
        value_62 = value_61
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_49, value_51, value_63], 3)
        local_t2p_l97_710aa6b62f_64 = _Cell(value_64)
        value_66 = local_t2p_l97_710aa6b62f_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_67, True)
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_12, value_70], 2)
        local_t2p_l98_fb80d8a83a_71 = _Cell(value_71)
        value_73 = local_t2p_l98_fb80d8a83a_71
        value_74 = value_73
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_74, "withProps", True, True)
        return value_75
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_76
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_createShadow__a9390d477b = False
def fn_vendor_cordis_src_utils_ts_createShadow__a9390d477b(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3, local_t2p_l103_c6600a5705_4, local_t2p_l104_7e36effbcb_5, local_t2p_l105_94afa48e74_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_createShadow__a9390d477b"
    if not _by_value:
        local_t2p_l102_cfdbf1cea5_3 = local_t2p_l102_cfdbf1cea5_3._value if not local_t2p_l102_cfdbf1cea5_3._state else local_t2p_l102_cfdbf1cea5_3.get()
        local_t2p_l103_c6600a5705_4 = local_t2p_l103_c6600a5705_4._value if not local_t2p_l103_c6600a5705_4._state else local_t2p_l103_c6600a5705_4.get()
        local_t2p_l104_7e36effbcb_5 = local_t2p_l104_7e36effbcb_5._value if not local_t2p_l104_7e36effbcb_5._state else local_t2p_l104_7e36effbcb_5.get()
        local_t2p_l105_94afa48e74_6 = local_t2p_l105_94afa48e74_6._value if not local_t2p_l105_94afa48e74_6._state else local_t2p_l105_94afa48e74_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_createShadow__a9390d477b, unit_232313f05355, unit_2f7f16dcf2c4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ada3219970d7, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_createShadow__a9390d477b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_a as unit_ada3219970d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_createShadow__a9390d477b = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l106_ce297db04e_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defSite", False, True)
        local_t2p_l107_4e12ac27c8_10 = value_10
        value_12 = local_t2p_l104_7e36effbcb_5
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = local_t2p_l105_94afa48e74_6
            return value_18
        else:
            pass
        value_19 = local_t2p_l106_ce297db04e_8
        def value_20():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_20()
            return _Function(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0, invoke, clone, state._function_code(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0), (state, ))
        value_21 = value_20()
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:3888", "getPropertyDescriptor", 2.0, "", True, True, value_21, True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = local_t2p_l103_c6600a5705_4
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l104_7e36effbcb_5
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_25, value_27], 2)
        local_t2p_l108_d9cd7b3475_28 = _Cell(value_28)
        value_30 = local_t2p_l108_d9cd7b3475_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_31, "getPropertyDescriptor", True, True)
        local_t2p_l109_9cb708f1bd_32 = value_32
        value_34 = local_t2p_l109_9cb708f1bd_32
        value_35 = value_34.tag
        value_36 = value_35 == 0
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l109_9cb708f1bd_32
            value_39 = value_38.tag
            value_40 = value_39 == 1
            value_37 = value_40
        if value_37:
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_41 = value_42
        else:
            value_43 = local_t2p_l109_9cb708f1bd_32
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "value", True)
            value_41 = value_44
        value_45 = value_41
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_45, True)
        value_47 = local_t2p_l106_ce297db04e_8
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
        value_50 = not (value_49)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
        if value_53:
            value_54 = local_t2p_l105_94afa48e74_6
            return value_54
        else:
            pass
        value_55 = local_t2p_l107_4e12ac27c8_10
        value_56 = local_t2p_l106_ce297db04e_8
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        value_58 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_58 = value_58._value if not value_58._state else value_58.get()
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_58, "symbols", True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "shadow", True)
        value_61 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_57, value_60, True)
        local_t2p_l110_ea352cdc7a_61 = value_61
        value_63 = local_t2p_l110_ea352cdc7a_61
        value_64 = value_63.tag
        value_65 = value_64 == 0
        value_66 = value_65
        if not value_65:
            value_67 = local_t2p_l110_ea352cdc7a_61
            value_68 = value_67.tag
            value_69 = value_68 == 1
            value_66 = value_69
        if value_66:
            value_71 = local_t2p_l106_ce297db04e_8
            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
            value_70 = value_72
        else:
            value_73 = local_t2p_l110_ea352cdc7a_61
            value_70 = value_73
        value_74 = value_70
        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_74, True)
        def value_76():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_76()
            return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193), (state, ))
        value_77 = value_76()
        value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:5118", "withProp", 3.0, "", True, True, value_77, True)
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_80 = local_t2p_l105_94afa48e74_6
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l104_7e36effbcb_5
        value_83 = _Cell(value_82)
        value_84 = local_t2p_l102_cfdbf1cea5_3
        local_t2p_l111_90fcc95819_84 = value_84
        value_86 = local_t2p_l111_90fcc95819_84
        value_87 = "extend"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_86, value_88, True)
        local_t2p_l112_d2555c70f0_89 = value_89
        value_91 = local_t2p_l111_90fcc95819_84
        value_92 = local_t2p_l112_d2555c70f0_89
        value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_91, value_92, True)
        local_t2p_l113_2af19f2002_93 = value_93
        value_95 = local_t2p_l113_2af19f2002_93
        value_96 = local_t2p_l111_90fcc95819_84
        value_97 = local_t2p_l112_d2555c70f0_89
        value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l114_c1b047f1d0_98 = value_98
        value_100 = local_t2p_l114_c1b047f1d0_98
        value_101 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_101 = value_101._value if not value_101._state else value_101.get()
        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_101, "symbols", True)
        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "shadow", True)
        value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_103, True)
        value_105 = local_t2p_l107_4e12ac27c8_10
        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
        value_107 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_100, value_104, value_106, True)
        value_108 = local_t2p_l114_c1b047f1d0_98
        value_109 = value_108
        value_110 = _Cell(value_109)
        value_111 = _Vector([value_110], 1)
        local_t2p_l115_7d3eede67d_111 = _Cell(value_111)
        value_113 = local_t2p_l115_7d3eede67d_111
        value_114 = value_113
        value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_95, value_96, value_97, value_114, True)
        value_116 = value_115
        value_117 = _Cell(value_116)
        value_118 = _Vector([value_81, value_83, value_117], 3)
        local_t2p_l116_1b5eaeac14_118 = _Cell(value_118)
        value_120 = local_t2p_l116_1b5eaeac14_118
        value_121 = value_120
        value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_78, value_79, value_121, "withProp", True, True)
        return value_122
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_123
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e = False
def fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d = False
def fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d(state, local_t2p_l495_67f356c5ec_0, local_t2p_l496_5b2a6fdfe1_1, local_t2p_l497_ae6655a79d_2, local_t2p_l498_469f77a78e_3, local_t2p_l499_e1383f4d52_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d"
    if not _by_value:
        local_t2p_l495_67f356c5ec_0 = local_t2p_l495_67f356c5ec_0._value if not local_t2p_l495_67f356c5ec_0._state else local_t2p_l495_67f356c5ec_0.get()
        local_t2p_l496_5b2a6fdfe1_1 = local_t2p_l496_5b2a6fdfe1_1._value if not local_t2p_l496_5b2a6fdfe1_1._state else local_t2p_l496_5b2a6fdfe1_1.get()
        local_t2p_l497_ae6655a79d_2 = local_t2p_l497_ae6655a79d_2._value if not local_t2p_l497_ae6655a79d_2._state else local_t2p_l497_ae6655a79d_2.get()
        local_t2p_l499_e1383f4d52_4 = local_t2p_l499_e1383f4d52_4._value if not local_t2p_l499_e1383f4d52_4._state else local_t2p_l499_e1383f4d52_4.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d, unit_51fda80c043a, unit_8280125bd534
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_4713_07a8d88c1d = True
    try:
        value_6 = local_t2p_l495_67f356c5ec_0
        value_7 = local_t2p_l499_e1383f4d52_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l496_5b2a6fdfe1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l497_ae6655a79d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l499_e1383f4d52_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l499_e1383f4d52_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l499_e1383f4d52_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_fn_4713___1fc696b8e7(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, local_t2p_l564_efa1141083_0, local_t2p_l565_579a05e406_1, local_t2p_l566_9f1d9cc683_2, local_t2p_l567_87123bd059_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536"
    if not _by_value:
        local_t2p_l564_efa1141083_0 = local_t2p_l564_efa1141083_0._value if not local_t2p_l564_efa1141083_0._state else local_t2p_l564_efa1141083_0.get()
        local_t2p_l565_579a05e406_1 = local_t2p_l565_579a05e406_1._value if not local_t2p_l565_579a05e406_1._state else local_t2p_l565_579a05e406_1.get()
        local_t2p_l567_87123bd059_3 = local_t2p_l567_87123bd059_3._value if not local_t2p_l567_87123bd059_3._state else local_t2p_l567_87123bd059_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536 = True
    try:
        value_5 = local_t2p_l565_579a05e406_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l567_87123bd059_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l564_efa1141083_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l567_87123bd059_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l567_87123bd059_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l567_87123bd059_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l567_87123bd059_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = fn_vendor_cordis_src_utils_ts_createShadow__a9390d477b(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_11166__9b7cb7bad9 = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_11166__9b7cb7bad9(state, local_t2p_l723_b1605f31d7_0, local_t2p_l724_f6c3da6884_1, local_t2p_l725_4c74794d5e_2, local_t2p_l726_e7c44aaf9c_3, local_t2p_l727_e2574c6b2b_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_11166__9b7cb7bad9"
    if not _by_value:
        local_t2p_l723_b1605f31d7_0 = local_t2p_l723_b1605f31d7_0._value if not local_t2p_l723_b1605f31d7_0._state else local_t2p_l723_b1605f31d7_0.get()
        local_t2p_l724_f6c3da6884_1 = local_t2p_l724_f6c3da6884_1._value if not local_t2p_l724_f6c3da6884_1._state else local_t2p_l724_f6c3da6884_1.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_11166__9b7cb7bad9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_11166__9b7cb7bad9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_11166__9b7cb7bad9 = True
    try:
        value_6 = local_t2p_l724_f6c3da6884_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "stack", True)
        local_t2p_l728_caa1846780_8 = value_8
        value_10 = local_t2p_l728_caa1846780_8
        value_11 = "split"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l729_b24802e782_13 = value_13
        value_15 = local_t2p_l728_caa1846780_8
        value_16 = local_t2p_l729_b24802e782_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l730_a369769739_17 = value_17
        value_19 = local_t2p_l730_a369769739_17
        value_20 = local_t2p_l728_caa1846780_8
        value_21 = local_t2p_l729_b24802e782_13
        value_22 = "\n"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l731_e461b371ea_25 = _Cell(value_25)
        value_27 = local_t2p_l731_e461b371ea_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        local_t2p_l732_e28acc78b3_30 = value_30
        value_32 = local_t2p_l732_e28acc78b3_30
        value_33 = "slice"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l733_6213e045f8_35 = value_35
        value_37 = local_t2p_l732_e28acc78b3_30
        value_38 = local_t2p_l733_6213e045f8_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l734_5594816b35_39 = value_39
        value_41 = local_t2p_l734_5594816b35_39
        value_42 = local_t2p_l732_e28acc78b3_30
        value_43 = local_t2p_l733_6213e045f8_35
        value_44 = 3.0
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
        value_46 = local_t2p_l723_b1605f31d7_0
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_46, True)
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l735_f2e3b34d93_49 = _Cell(value_49)
        value_51 = local_t2p_l735_f2e3b34d93_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_52, True)
        value_54 = value_53
        return value_54
        return None
    except _Return as returned:
        return returned.value
