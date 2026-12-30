# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207, unit_5b13a77dc822, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__3d35889207 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l98_fb80d8a83a_5 = _Cell(value_5)
        value_7 = local_t2p_l98_fb80d8a83a_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3, unit_5f1acd6a945c, unit_633a2436f9b6, unit_bfeebae9a157
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__c6b413f4d3 = True
    try:
        def value_1():
            def invoke():
                return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9(state)
            def clone():
                return value_1()
            return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "defineProperty", "@deepseek-ai/cosmokit", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9(state)
            def clone():
                return value_5()
            return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "@deepseek-ai/cosmokit", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state)
            def clone():
                return value_9()
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "getTraceable", "./utils.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state)
            def clone():
                return value_13()
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "normalizeServiceName", "./utils.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state)
            def clone():
                return value_17()
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "symbols", "./utils.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6(state)
            def clone():
                return value_21()
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_module__24185388a6), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "withProps", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24], 6)
        local_t2p_l100_b145b592de_25 = _Cell(value_25)
        value_27 = local_t2p_l100_b145b592de_25
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1 = False
def fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
        local_t2p_l157_50fb04dc1b_2 = local_t2p_l157_50fb04dc1b_2._value if not local_t2p_l157_50fb04dc1b_2._state else local_t2p_l157_50fb04dc1b_2.get()
        local_t2p_l158_d72a5b5a82_3 = local_t2p_l158_d72a5b5a82_3._value if not local_t2p_l158_d72a5b5a82_3._state else local_t2p_l158_d72a5b5a82_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1, unit_51fda80c043a, unit_abed5a0c2429
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_c05338e9a1 = True
    try:
        value_5 = local_t2p_l155_a896252f35_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l156_cfe87aebb9_1
        value_8 = local_t2p_l157_50fb04dc1b_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l157_50fb04dc1b_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = local_t2p_l158_d72a5b5a82_3
        value_13 = _Cell(value_12)
        value_14 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353(state, value_6, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1076_59c4e6b488 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1076_59c4e6b488(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, local_t2p_l305_b60955803d_4, local_t2p_l306_e215249c92_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1076_59c4e6b488"
    if not _by_value:
        local_t2p_l305_b60955803d_4 = local_t2p_l305_b60955803d_4._value if not local_t2p_l305_b60955803d_4._state else local_t2p_l305_b60955803d_4.get()
        local_t2p_l306_e215249c92_5 = local_t2p_l306_e215249c92_5._value if not local_t2p_l306_e215249c92_5._state else local_t2p_l306_e215249c92_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1076_59c4e6b488, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1076_59c4e6b488:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1076_59c4e6b488 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:4118", "isSpecialProperty", 1.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l306_e215249c92_5
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l307_165bfd6498_13 = _Cell(value_13)
        value_15 = local_t2p_l307_165bfd6498_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_16, "isSpecialProperty", True, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l308_3e54626ab3_19 = value_19
            value_21 = local_t2p_l308_3e54626ab3_19
            value_22 = "has"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
            local_t2p_l309_1a90556cb8_24 = value_24
            value_26 = local_t2p_l308_3e54626ab3_19
            value_27 = local_t2p_l309_1a90556cb8_24
            value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
            local_t2p_l310_3975a271aa_28 = value_28
            value_30 = local_t2p_l310_3975a271aa_28
            value_31 = local_t2p_l308_3e54626ab3_19
            value_32 = local_t2p_l309_1a90556cb8_24
            value_33 = local_t2p_l305_b60955803d_4
            value_34 = _Cell(value_33)
            value_35 = local_t2p_l306_e215249c92_5
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_34, value_36], 2)
            local_t2p_l311_53ad2dc0e0_37 = _Cell(value_37)
            value_39 = local_t2p_l311_53ad2dc0e0_37
            value_40 = value_39
            value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_40, True)
            value_42 = value_41
            return value_42
        else:
            pass
        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l312_ab6f8b126c_43 = value_43
        value_45 = local_t2p_l312_ab6f8b126c_43
        value_46 = "has"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
        local_t2p_l313_f74b5ddcdd_48 = value_48
        value_50 = local_t2p_l312_ab6f8b126c_43
        value_51 = local_t2p_l313_f74b5ddcdd_48
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
        local_t2p_l314_1c638b37ab_52 = value_52
        value_54 = local_t2p_l314_1c638b37ab_52
        value_55 = local_t2p_l312_ab6f8b126c_43
        value_56 = local_t2p_l313_f74b5ddcdd_48
        value_57 = local_t2p_l305_b60955803d_4
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l306_e215249c92_5
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_58, value_60], 2)
        local_t2p_l315_124c45f2b1_61 = _Cell(value_61)
        value_63 = local_t2p_l315_124c45f2b1_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_64, True)
        value_66 = value_65
        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66, True)
        if value_67:
            value_68 = True
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
            return value_69
        else:
            pass
        value_70 = local_t2p_l305_b60955803d_4
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "reflect", True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "props", True)
        value_73 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_73, "normalizeServiceName", "normalizeServiceName", True)
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_76 = local_t2p_l306_e215249c92_5
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_77], 1)
        local_t2p_l316_152145f1e3_78 = _Cell(value_78)
        value_80 = local_t2p_l316_152145f1e3_78
        value_81 = value_80
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_81, "normalizeServiceName", True, True)
        value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_72, value_82, True)
        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_83, True)
        value_85 = not (value_84)
        value_86 = value_85
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87, True)
        value_89 = not (value_88)
        value_90 = value_89
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
        return value_91
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_92
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad(state, local_t2p_l391_0a6d4143c5_0, local_t2p_l392_0156687b58_1, local_t2p_l393_684f42a4bb_2, local_t2p_l394_ee865972b1_3, local_t2p_l395_a63f6b0a08_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad"
    if not _by_value:
        local_t2p_l391_0a6d4143c5_0 = local_t2p_l391_0a6d4143c5_0._value if not local_t2p_l391_0a6d4143c5_0._state else local_t2p_l391_0a6d4143c5_0.get()
        local_t2p_l392_0156687b58_1 = local_t2p_l392_0156687b58_1._value if not local_t2p_l392_0156687b58_1._state else local_t2p_l392_0156687b58_1.get()
        local_t2p_l393_684f42a4bb_2 = local_t2p_l393_684f42a4bb_2._value if not local_t2p_l393_684f42a4bb_2._state else local_t2p_l393_684f42a4bb_2.get()
        local_t2p_l394_ee865972b1_3 = local_t2p_l394_ee865972b1_3._value if not local_t2p_l394_ee865972b1_3._state else local_t2p_l394_ee865972b1_3.get()
        local_t2p_l395_a63f6b0a08_4 = local_t2p_l395_a63f6b0a08_4._value if not local_t2p_l395_a63f6b0a08_4._state else local_t2p_l395_a63f6b0a08_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad, unit_1e10c5c55ee0, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_9 as unit_1e10c5c55ee0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad = True
    try:
        value_6 = local_t2p_l395_a63f6b0a08_4
        value_7 = local_t2p_l395_a63f6b0a08_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = local_t2p_l391_0a6d4143c5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l392_0156687b58_1
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l393_684f42a4bb_2
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l394_ee865972b1_3
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                value_25 = capture3._value if not capture3._state else capture3.get()
                value_26 = _Cell(value_25)
                return value_17(value_20, value_22, value_24, value_26)
            return _Function(unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8, invoke, clone, state._function_code(unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_async_1_4f60f57ff8), (state, capture0, capture1, capture2, capture3,))
        value_27 = value_17(value_10, value_12, value_14, value_16)
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_6, value_8, value_27, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9(state, local_t2p_l528_c499f3437c_0, local_t2p_l529_e1ecbfe862_1, local_t2p_l530_ba9203539e_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9"
    if not _by_value:
        local_t2p_l528_c499f3437c_0 = local_t2p_l528_c499f3437c_0._value if not local_t2p_l528_c499f3437c_0._state else local_t2p_l528_c499f3437c_0.get()
        local_t2p_l529_e1ecbfe862_1 = local_t2p_l529_e1ecbfe862_1._value if not local_t2p_l529_e1ecbfe862_1._state else local_t2p_l529_e1ecbfe862_1.get()
        local_t2p_l530_ba9203539e_2 = local_t2p_l530_ba9203539e_2._value if not local_t2p_l530_ba9203539e_2._state else local_t2p_l530_ba9203539e_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9, unit_1e1d5992a89a, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_fe744c1bc9 = True
    try:
        value_4 = local_t2p_l528_c499f3437c_0
        value_5 = local_t2p_l529_e1ecbfe862_1
        value_6 = local_t2p_l530_ba9203539e_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l530_ba9203539e_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = local_t2p_l530_ba9203539e_2
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 2.0, True)
        value_13 = unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe(state, value_4, value_5, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1822_fc7ba5c59b = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1822_fc7ba5c59b(state, local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1, local_t2p_l724_f6c3da6884_2, local_t2p_l725_4c74794d5e_3, local_t2p_l726_e7c44aaf9c_4, local_t2p_l727_e2574c6b2b_5, local_t2p_l728_caa1846780_6, local_t2p_l729_b24802e782_7, local_t2p_l730_a369769739_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1822_fc7ba5c59b"
    if not _by_value:
        local_t2p_l723_b1605f31d7_1 = local_t2p_l723_b1605f31d7_1._value if not local_t2p_l723_b1605f31d7_1._state else local_t2p_l723_b1605f31d7_1.get()
        local_t2p_l724_f6c3da6884_2 = local_t2p_l724_f6c3da6884_2._value if not local_t2p_l724_f6c3da6884_2._state else local_t2p_l724_f6c3da6884_2.get()
        local_t2p_l728_caa1846780_6 = local_t2p_l728_caa1846780_6._value if not local_t2p_l728_caa1846780_6._state else local_t2p_l728_caa1846780_6.get()
        local_t2p_l729_b24802e782_7 = local_t2p_l729_b24802e782_7._value if not local_t2p_l729_b24802e782_7._state else local_t2p_l729_b24802e782_7.get()
        local_t2p_l730_a369769739_8 = local_t2p_l730_a369769739_8._value if not local_t2p_l730_a369769739_8._state else local_t2p_l730_a369769739_8.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1822_fc7ba5c59b, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1822_fc7ba5c59b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1822_fc7ba5c59b = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "service", False, True)
        local_t2p_l731_e461b371ea_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mixin", False, True)
        local_t2p_l732_e28acc78b3_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l733_6213e045f8_14 = value_14
        value_16 = local_t2p_l731_e461b371ea_10
        value_17 = local_t2p_l723_b1605f31d7_1
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = local_t2p_l728_caa1846780_6
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l730_a369769739_8
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_21, value_23], 2)
        local_t2p_l734_5594816b35_24 = _Cell(value_24)
        value_26 = local_t2p_l734_5594816b35_24
        value_27 = value_26
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_27, "getTarget", True, True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_28, True)
        value_30 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_30, "isNullable", "isNullable", True)
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_33 = local_t2p_l731_e461b371ea_10
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l735_f2e3b34d93_36 = _Cell(value_36)
        value_38 = local_t2p_l735_f2e3b34d93_36
        value_39 = value_38
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_39, "isNullable", True, True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = local_t2p_l731_e461b371ea_10
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            return value_43
        else:
            pass
        value_44 = local_t2p_l732_e28acc78b3_12
        value_45 = local_t2p_l729_b24802e782_7
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        if value_46:
            value_48 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_48 = value_48._value if not value_48._state else value_48.get()
            value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_48, "withProps", "withProps", True)
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_51 = local_t2p_l729_b24802e782_7
            value_52 = _Cell(value_51)
            value_53 = local_t2p_l731_e461b371ea_10
            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_52, value_55], 2)
            local_t2p_l736_ceda6febf0_56 = _Cell(value_56)
            value_58 = local_t2p_l736_ceda6febf0_56
            value_59 = value_58
            value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_59, "withProps", True, True)
            value_47 = value_60
        else:
            value_61 = local_t2p_l731_e461b371ea_10
            value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
            value_47 = value_62
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_47, True)
        value_64 = local_t2p_l733_6213e045f8_14
        value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l737_ae3796d40f_65 = value_65
        value_67 = local_t2p_l737_ae3796d40f_65
        value_68 = "get"
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
        local_t2p_l738_fd51c84d26_70 = value_70
        value_72 = local_t2p_l737_ae3796d40f_65
        value_73 = local_t2p_l738_fd51c84d26_70
        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
        local_t2p_l739_4aee615c49_74 = value_74
        value_76 = local_t2p_l739_4aee615c49_74
        value_77 = local_t2p_l737_ae3796d40f_65
        value_78 = local_t2p_l738_fd51c84d26_70
        value_79 = local_t2p_l731_e461b371ea_10
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l724_f6c3da6884_2
        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
        value_84 = _Cell(value_83)
        value_85 = local_t2p_l732_e28acc78b3_12
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = _Cell(value_86)
        value_88 = _Vector([value_81, value_84, value_87], 3)
        local_t2p_l740_230f100a43_88 = _Cell(value_88)
        value_90 = local_t2p_l740_230f100a43_88
        value_91 = value_90
        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_91, True)
        value_93 = value_92
        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_93, True)
        value_95 = local_t2p_l733_6213e045f8_14
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
        value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_96, True)
        value_98 = value_97
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
        value_100 = "function"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_99, value_101, True)
        value_103 = not (value_102)
        value_104 = value_103
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_104,))
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
        if value_106:
            value_107 = local_t2p_l733_6213e045f8_14
            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
            return value_108
        else:
            pass
        value_109 = local_t2p_l733_6213e045f8_14
        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
        local_t2p_l741_e8080ec6eb_110 = value_110
        value_112 = local_t2p_l741_e8080ec6eb_110
        value_113 = "bind"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_112, value_114, True)
        local_t2p_l742_10aee942ea_115 = value_115
        value_117 = local_t2p_l741_e8080ec6eb_110
        value_118 = local_t2p_l742_10aee942ea_115
        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_117, value_118, True)
        local_t2p_l743_aba8945b7f_119 = value_119
        value_121 = local_t2p_l743_aba8945b7f_119
        value_122 = local_t2p_l741_e8080ec6eb_110
        value_123 = local_t2p_l742_10aee942ea_115
        value_124 = local_t2p_l732_e28acc78b3_12
        value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
        local_t2p_l744_2ee26dfba0_125 = value_125
        value_127 = local_t2p_l744_2ee26dfba0_125
        value_128 = value_127.tag
        value_129 = value_128 == 0
        value_130 = value_129
        if not value_129:
            value_131 = local_t2p_l744_2ee26dfba0_125
            value_132 = value_131.tag
            value_133 = value_132 == 1
            value_130 = value_133
        if value_130:
            value_135 = local_t2p_l731_e461b371ea_10
            value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135, True)
            value_134 = value_136
        else:
            value_137 = local_t2p_l744_2ee26dfba0_125
            value_134 = value_137
        value_138 = value_134
        value_139 = _Cell(value_138)
        value_140 = _Vector([value_139], 1)
        local_t2p_l745_f8b0d923a9_140 = _Cell(value_140)
        value_142 = local_t2p_l745_f8b0d923a9_140
        value_143 = value_142
        value_144 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_122, value_123, value_143, True)
        value_145 = value_144
        return value_145
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_146
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83(state, local_t2p_l778_53aa33fb10_0, local_t2p_l779_c8c1da2317_1, local_t2p_l780_fbfd6948bc_2, local_t2p_l781_c47e86511d_3, local_t2p_l782_9fb05ece17_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83"
    if not _by_value:
        local_t2p_l778_53aa33fb10_0 = local_t2p_l778_53aa33fb10_0._value if not local_t2p_l778_53aa33fb10_0._state else local_t2p_l778_53aa33fb10_0.get()
        local_t2p_l779_c8c1da2317_1 = local_t2p_l779_c8c1da2317_1._value if not local_t2p_l779_c8c1da2317_1._state else local_t2p_l779_c8c1da2317_1.get()
        local_t2p_l780_fbfd6948bc_2 = local_t2p_l780_fbfd6948bc_2._value if not local_t2p_l780_fbfd6948bc_2._state else local_t2p_l780_fbfd6948bc_2.get()
        local_t2p_l781_c47e86511d_3 = local_t2p_l781_c47e86511d_3._value if not local_t2p_l781_c47e86511d_3._state else local_t2p_l781_c47e86511d_3.get()
        local_t2p_l782_9fb05ece17_4 = local_t2p_l782_9fb05ece17_4._value if not local_t2p_l782_9fb05ece17_4._state else local_t2p_l782_9fb05ece17_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83, unit_17c2fe8cd71e, unit_232313f05355, unit_486a33170457, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_c99dae8318a7, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_d0ec60ab83 = True
    try:
        value_6 = local_t2p_l782_9fb05ece17_4
        value_7 = local_t2p_l780_fbfd6948bc_2
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        local_t2p_l783_2669cbf378_8 = value_8
        value_10 = local_t2p_l783_2669cbf378_8
        value_11 = "accessor"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l784_c1f4f6aa18_13 = value_13
        value_15 = local_t2p_l783_2669cbf378_8
        value_16 = local_t2p_l784_c1f4f6aa18_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l785_e1d90031cb_17 = value_17
        value_19 = local_t2p_l785_e1d90031cb_17
        value_20 = local_t2p_l783_2669cbf378_8
        value_21 = local_t2p_l784_c1f4f6aa18_13
        value_22 = local_t2p_l782_9fb05ece17_4
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "value_18157", True)
        value_24 = _Cell(value_23)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l786_6ad99cade3_25 = value_25
        value_27 = local_t2p_l786_6ad99cade3_25
        value_28 = local_t2p_l781_c47e86511d_3
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l782_9fb05ece17_4
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_30, "getTarget_18015", True)
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l782_9fb05ece17_4
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_33, "key_18152", True)
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _Cell(value_37)
                value_39 = capture1._value if not capture1._state else capture1.get()
                value_40 = _Cell(value_39)
                value_41 = capture2._value if not capture2._state else capture2.get()
                value_42 = _Cell(value_41)
                return value_36(value_38, value_40, value_42)
            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8), (state, capture0, capture1, capture2,))
        value_43 = value_36(value_29, value_32, value_35)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 2.0, "", False, True, value_43, True)
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "get", value_44, True)
        value_46 = local_t2p_l786_6ad99cade3_25
        value_47 = local_t2p_l781_c47e86511d_3
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l782_9fb05ece17_4
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_49, "getTarget_18015", True)
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l782_9fb05ece17_4
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_52, "key_18152", True)
        value_54 = _Cell(value_53)
        def value_55(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _Cell(value_56)
                value_58 = capture1._value if not capture1._state else capture1.get()
                value_59 = _Cell(value_58)
                value_60 = capture2._value if not capture2._state else capture2.get()
                value_61 = _Cell(value_60)
                return value_55(value_57, value_59, value_61)
            return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_call_18_1bf6fafa92), (state, capture0, capture1, capture2,))
        value_62 = value_55(value_48, value_51, value_54)
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 3.0, "", False, True, value_62, True)
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "set", value_63, True)
        value_65 = local_t2p_l786_6ad99cade3_25
        value_66 = value_65
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_24, value_67], 2)
        local_t2p_l787_046bc2e8f1_68 = _Cell(value_68)
        value_70 = local_t2p_l787_046bc2e8f1_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_71, True)
        value_73 = value_72
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_73, True)
        value_75 = local_t2p_l782_9fb05ece17_4
        value_76 = local_t2p_l778_53aa33fb10_0
        value_77 = _Cell(value_76)
        value_78 = local_t2p_l779_c8c1da2317_1
        value_79 = _Cell(value_78)
        value_80 = local_t2p_l780_fbfd6948bc_2
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l781_c47e86511d_3
        value_83 = _Cell(value_82)
        def value_84(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                value_87 = _Cell(value_86)
                value_88 = capture1._value if not capture1._state else capture1.get()
                value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                value_90 = _Cell(value_89)
                value_91 = capture2._value if not capture2._state else capture2.get()
                value_92 = _Cell(value_91)
                value_93 = capture3._value if not capture3._state else capture3.get()
                value_94 = _Cell(value_93)
                return value_84(value_87, value_90, value_92, value_94)
            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77), (state, capture0, capture1, capture2, capture3,))
        value_95 = value_84(value_77, value_79, value_81, value_83)
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_75, value_95, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f(state, local_t2p_l813_c80be2be52_0, local_t2p_l814_96e50a172b_1, local_t2p_l815_2b5c5f8886_2, local_t2p_l816_7a38bb7514_3, local_t2p_l817_3c945fe32a_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f"
    if not _by_value:
        local_t2p_l813_c80be2be52_0 = local_t2p_l813_c80be2be52_0._value if not local_t2p_l813_c80be2be52_0._state else local_t2p_l813_c80be2be52_0.get()
        local_t2p_l814_96e50a172b_1 = local_t2p_l814_96e50a172b_1._value if not local_t2p_l814_96e50a172b_1._state else local_t2p_l814_96e50a172b_1.get()
        local_t2p_l815_2b5c5f8886_2 = local_t2p_l815_2b5c5f8886_2._value if not local_t2p_l815_2b5c5f8886_2._state else local_t2p_l815_2b5c5f8886_2.get()
        local_t2p_l816_7a38bb7514_3 = local_t2p_l816_7a38bb7514_3._value if not local_t2p_l816_7a38bb7514_3._state else local_t2p_l816_7a38bb7514_3.get()
        local_t2p_l817_3c945fe32a_4 = local_t2p_l817_3c945fe32a_4._value if not local_t2p_l817_3c945fe32a_4._state else local_t2p_l817_3c945fe32a_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f, unit_73e301235121, unit_a28d0c353178, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f = True
    try:
        value_6 = local_t2p_l817_3c945fe32a_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:18151:18163:arrayPattern", True)
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_7, 2.0, True)
        value_9 = local_t2p_l817_3c945fe32a_4
        value_10 = local_t2p_l813_c80be2be52_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l814_96e50a172b_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l815_2b5c5f8886_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l816_7a38bb7514_3
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                value_25 = capture2._value if not capture2._state else capture2.get()
                value_26 = _Cell(value_25)
                value_27 = capture3._value if not capture3._state else capture3.get()
                value_28 = _Cell(value_27)
                return value_18(value_21, value_24, value_26, value_28)
            return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_9101ae48d9), (state, capture0, capture1, capture2, capture3,))
        value_29 = value_18(value_11, value_13, value_15, value_17)
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_9, value_29, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1969_9a2f76eb1f = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1969_9a2f76eb1f(state, local_t2p_l986_7abf4359b2_0, local_t2p_l987_128bf4d0e4_1, local_t2p_l988_22dce53925_2, local_t2p_l989_7163d6439f_3, local_t2p_l990_71e5d6f3a1_4, local_t2p_l991_c63456b38a_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1969_9a2f76eb1f"
    if not _by_value:
        local_t2p_l987_128bf4d0e4_1 = local_t2p_l987_128bf4d0e4_1._value if not local_t2p_l987_128bf4d0e4_1._state else local_t2p_l987_128bf4d0e4_1.get()
        local_t2p_l991_c63456b38a_5 = local_t2p_l991_c63456b38a_5._value if not local_t2p_l991_c63456b38a_5._state else local_t2p_l991_c63456b38a_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1969_9a2f76eb1f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1969_9a2f76eb1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1969_9a2f76eb1f = True
    try:
        value_7 = local_t2p_l987_128bf4d0e4_1
        local_t2p_l992_84ffb169fd_7 = value_7
        value_9 = local_t2p_l992_84ffb169fd_7
        value_10 = "trace"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l993_41c02d6681_12 = value_12
        value_14 = local_t2p_l992_84ffb169fd_7
        value_15 = local_t2p_l993_41c02d6681_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l994_e408dcbc06_16 = value_16
        value_18 = local_t2p_l994_e408dcbc06_16
        value_19 = local_t2p_l992_84ffb169fd_7
        value_20 = local_t2p_l993_41c02d6681_12
        value_21 = local_t2p_l991_c63456b38a_5
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l995_e0740b51c7_23 = _Cell(value_23)
        value_25 = local_t2p_l995_e0740b51c7_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc(state, local_t2p_l996_fe74c5e2ac_0, local_t2p_l997_2b492acdb8_1, local_t2p_l998_cf72a4614e_2, local_t2p_l999_3cd42adecc_3, local_t2p_l1000_690feb8b54_4, local_t2p_l1001_6a48753693_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc"
    if not _by_value:
        local_t2p_l996_fe74c5e2ac_0 = local_t2p_l996_fe74c5e2ac_0._value if not local_t2p_l996_fe74c5e2ac_0._state else local_t2p_l996_fe74c5e2ac_0.get()
        local_t2p_l997_2b492acdb8_1 = local_t2p_l997_2b492acdb8_1._value if not local_t2p_l997_2b492acdb8_1._state else local_t2p_l997_2b492acdb8_1.get()
        local_t2p_l998_cf72a4614e_2 = local_t2p_l998_cf72a4614e_2._value if not local_t2p_l998_cf72a4614e_2._state else local_t2p_l998_cf72a4614e_2.get()
        local_t2p_l999_3cd42adecc_3 = local_t2p_l999_3cd42adecc_3._value if not local_t2p_l999_3cd42adecc_3._state else local_t2p_l999_3cd42adecc_3.get()
        local_t2p_l1001_6a48753693_5 = local_t2p_l1001_6a48753693_5._value if not local_t2p_l1001_6a48753693_5._state else local_t2p_l1001_6a48753693_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc = True
    try:
        value_7 = local_t2p_l996_fe74c5e2ac_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l997_2b492acdb8_1
        value_10 = local_t2p_l1001_6a48753693_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l998_cf72a4614e_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l999_3cd42adecc_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1001_6a48753693_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = fn_vendor_cordis_src_reflect_ts_t2p_fn_1969_9a2f76eb1f(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd = False
def fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd, unit_73e301235121, unit_bfeebae9a157
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_export__14821ff1dd = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:7473", "locate", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50 = False
def fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50(state) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50"
    global _linked_fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50, unit_0318d9b8e7b9
    if not _linked_fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        _linked_fn_vendor_cordis_src_reflect_ts__initializa_1a8aa3ea50 = True
    try:
        value_1 = unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts__initializa_55d7715dbe(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
