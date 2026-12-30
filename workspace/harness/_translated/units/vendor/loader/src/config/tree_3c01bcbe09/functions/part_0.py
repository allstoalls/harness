# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
        local_t2p_l121_e79894b9e9_1 = local_t2p_l121_e79894b9e9_1._value if not local_t2p_l121_e79894b9e9_1._state else local_t2p_l121_e79894b9e9_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_4a3d7b0315 = True
    try:
        value_3 = local_t2p_l121_e79894b9e9_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "entry_3582", "entry", False, True)
        value_5 = local_t2p_l121_e79894b9e9_1
        value_6 = local_t2p_l120_83e9545801_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
        local_t2p_l152_3241db987f_2 = local_t2p_l152_3241db987f_2._value if not local_t2p_l152_3241db987f_2._state else local_t2p_l152_3241db987f_2.get()
        local_t2p_l154_d6377fcd0c_4 = local_t2p_l154_d6377fcd0c_4._value if not local_t2p_l154_d6377fcd0c_4._state else local_t2p_l154_d6377fcd0c_4.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8, unit_51fda80c043a, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8 = True
    try:
        value_6 = local_t2p_l150_e87f8ce08f_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l154_d6377fcd0c_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l151_9fc4f6207a_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l152_3241db987f_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l154_d6377fcd0c_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_fn__84b44ee861(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l157_50fb04dc1b_3 = _Cell(value_3)
        value_5 = local_t2p_l157_50fb04dc1b_3
        value_6 = local_t2p_l156_cfe87aebb9_1
        local_t2p_l158_d72a5b5a82_6 = value_6
        value_8 = local_t2p_l158_d72a5b5a82_6
        value_9 = "entries"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l159_6525af1b89_11 = value_11
        value_13 = local_t2p_l158_d72a5b5a82_6
        value_14 = local_t2p_l159_6525af1b89_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l160_dba3228c45_15 = value_15
        value_17 = local_t2p_l160_dba3228c45_15
        value_18 = local_t2p_l158_d72a5b5a82_6
        value_19 = local_t2p_l159_6525af1b89_11
        value_20 = _Vector([], 0)
        local_t2p_l161_56399994a4_20 = _Cell(value_20)
        value_22 = local_t2p_l161_56399994a4_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_5, value_25, True)
        value_27 = local_t2p_l157_50fb04dc1b_3
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_28, True)
        local_t2p_l162_8080691cd2_29 = value_29
        value_31 = local_t2p_l162_8080691cd2_29
        value_32 = "map"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l163_2b47db7f96_34 = value_34
        value_36 = local_t2p_l162_8080691cd2_29
        value_37 = local_t2p_l163_2b47db7f96_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l164_eedf7b2887_38 = value_38
        value_40 = local_t2p_l164_eedf7b2887_38
        value_41 = local_t2p_l162_8080691cd2_29
        value_42 = local_t2p_l163_2b47db7f96_34
        value_43 = local_t2p_l155_a896252f35_0
        value_44 = _Cell(value_43)
        def value_45(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                return value_45(value_47)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_cal_bbc10461f8), (state, capture0,))
        value_48 = value_45(value_44)
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_48, True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_50], 1)
        local_t2p_l165_e9f40e69ab_51 = _Cell(value_51)
        value_53 = local_t2p_l165_e9f40e69ab_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_54, True)
        value_56 = value_55
        local_t2p_l166_17780fbaaa_56 = value_56
        value_58 = local_t2p_l166_17780fbaaa_56
        value_59 = "filter"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l167_539316a31d_61 = value_61
        value_63 = local_t2p_l166_17780fbaaa_56
        value_64 = local_t2p_l167_539316a31d_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l168_b0cb593167_65 = value_65
        value_67 = local_t2p_l168_b0cb593167_65
        value_68 = local_t2p_l166_17780fbaaa_56
        value_69 = local_t2p_l167_539316a31d_61
        value_70 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_70 = value_70._value if not value_70._state else value_70.get()
        value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_70, "isNonNullable", "isNonNullable", True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_72], 1)
        local_t2p_l169_cfb1510321_73 = _Cell(value_73)
        value_75 = local_t2p_l169_cfb1510321_73
        value_76 = value_75
        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_76, True)
        value_78 = value_77
        return value_78
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_79
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b(state, local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b"
    if not _by_value:
        local_t2p_l294_45012bf809_0 = local_t2p_l294_45012bf809_0._value if not local_t2p_l294_45012bf809_0._state else local_t2p_l294_45012bf809_0.get()
        local_t2p_l295_2000fa4f39_1 = local_t2p_l295_2000fa4f39_1._value if not local_t2p_l295_2000fa4f39_1._state else local_t2p_l295_2000fa4f39_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b, unit_3828966b44ff, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_282457534b = True
    try:
        value_3 = local_t2p_l295_2000fa4f39_1
        value_4 = local_t2p_l295_2000fa4f39_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "id_5734", value_5, True)
        value_7 = local_t2p_l295_2000fa4f39_1
        value_8 = local_t2p_l294_45012bf809_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919(state, local_t2p_l328_670452ffce_0, local_t2p_l329_66e44cccec_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919"
    if not _by_value:
        local_t2p_l328_670452ffce_0 = local_t2p_l328_670452ffce_0._value if not local_t2p_l328_670452ffce_0._state else local_t2p_l328_670452ffce_0.get()
        local_t2p_l329_66e44cccec_1 = local_t2p_l329_66e44cccec_1._value if not local_t2p_l329_66e44cccec_1._state else local_t2p_l329_66e44cccec_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919, unit_1aaeea0ca1e1, unit_9cf40e83cb9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919 = True
    try:
        value_3 = local_t2p_l329_66e44cccec_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Infinity", True, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_4, True)
        value_6 = local_t2p_l329_66e44cccec_1
        value_7 = local_t2p_l328_670452ffce_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2), (state, capture0,))
        value_12 = value_9(value_8)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140(state, local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140"
    if not _by_value:
        local_t2p_l430_688a88d892_0 = local_t2p_l430_688a88d892_0._value if not local_t2p_l430_688a88d892_0._state else local_t2p_l430_688a88d892_0.get()
        local_t2p_l431_a3c7a6ae7b_1 = local_t2p_l431_a3c7a6ae7b_1._value if not local_t2p_l431_a3c7a6ae7b_1._state else local_t2p_l431_a3c7a6ae7b_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140, unit_4d89f1d7a209, unit_940be905919c, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140 = True
    try:
        value_3 = local_t2p_l431_a3c7a6ae7b_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "target_6693", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "tree", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "store", True)
        local_t2p_l432_a407c87dff_6 = value_6
        value_8 = local_t2p_l431_a3c7a6ae7b_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "member_7278", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "options", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "id", True)
        local_t2p_l433_9754cc4ce1_11 = value_11
        value_13 = local_t2p_l431_a3c7a6ae7b_1
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_13, "member_7278", True)
        local_t2p_l434_82ee72bd7a_14 = value_14
        value_16 = local_t2p_l432_a407c87dff_6
        value_17 = local_t2p_l433_9754cc4ce1_11
        value_18 = local_t2p_l434_82ee72bd7a_14
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_16, value_17, value_18, True, True)
        value_20 = local_t2p_l434_82ee72bd7a_14
        value_21 = value_20
        value_22 = value_21
        value_23 = local_t2p_l431_a3c7a6ae7b_1
        value_24 = local_t2p_l430_688a88d892_0
        value_25 = _Cell(value_24)
        def value_26(capture0):
            def invoke(argument1):
                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e(state, capture0, _Cell(argument1))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                return value_26(value_28)
            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e), (state, capture0,))
        value_29 = value_26(value_25)
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_29, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921(state, local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921"
    if not _by_value:
        local_t2p_l509_30ff9f5cf5_0 = local_t2p_l509_30ff9f5cf5_0._value if not local_t2p_l509_30ff9f5cf5_0._state else local_t2p_l509_30ff9f5cf5_0.get()
        local_t2p_l510_f728cb540b_1 = local_t2p_l510_f728cb540b_1._value if not local_t2p_l510_f728cb540b_1._state else local_t2p_l510_f728cb540b_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921 = True
    try:
        value_3 = local_t2p_l510_f728cb540b_1
        value_4 = local_t2p_l510_f728cb540b_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "target_6693", value_5, True)
        value_7 = local_t2p_l510_f728cb540b_1
        value_8 = local_t2p_l509_30ff9f5cf5_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000(state, local_t2p_l544_4bfd037262_0, local_t2p_l545_923cc8f8e1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000"
    if not _by_value:
        local_t2p_l544_4bfd037262_0 = local_t2p_l544_4bfd037262_0._value if not local_t2p_l544_4bfd037262_0._state else local_t2p_l544_4bfd037262_0.get()
        local_t2p_l545_923cc8f8e1_1 = local_t2p_l545_923cc8f8e1_1._value if not local_t2p_l545_923cc8f8e1_1._state else local_t2p_l545_923cc8f8e1_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000, unit_232313f05355, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5165b64000 = True
    try:
        value_3 = local_t2p_l545_923cc8f8e1_1
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l546_a6850d7b55_4 = value_4
        value_6 = local_t2p_l546_a6850d7b55_4
        value_7 = local_t2p_l545_923cc8f8e1_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "entry_6397", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "options", True)
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_6, value_9, True)
        value_11 = local_t2p_l546_a6850d7b55_4
        value_12 = value_11
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_12, True)
        value_14 = local_t2p_l545_923cc8f8e1_1
        value_15 = local_t2p_l544_4bfd037262_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_96015cd607), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60(state, local_t2p_l561_b018810c9d_0, local_t2p_l562_5ff29ab6b7_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60"
    if not _by_value:
        local_t2p_l561_b018810c9d_0 = local_t2p_l561_b018810c9d_0._value if not local_t2p_l561_b018810c9d_0._state else local_t2p_l561_b018810c9d_0.get()
        local_t2p_l562_5ff29ab6b7_1 = local_t2p_l562_5ff29ab6b7_1._value if not local_t2p_l562_5ff29ab6b7_1._state else local_t2p_l562_5ff29ab6b7_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6dd012dc60 = True
    try:
        value_3 = local_t2p_l562_5ff29ab6b7_1
        value_4 = local_t2p_l562_5ff29ab6b7_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "position_6366", value_5, True)
        value_7 = local_t2p_l562_5ff29ab6b7_1
        value_8 = local_t2p_l561_b018810c9d_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1, local_t2p_l774_f1bfee5ad1_2, local_t2p_l775_706758f197_3, local_t2p_l776_8a3d472d54_4, local_t2p_l777_73013fae5a_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55"
    if not _by_value:
        local_t2p_l772_01e028b4d2_0 = local_t2p_l772_01e028b4d2_0._value if not local_t2p_l772_01e028b4d2_0._state else local_t2p_l772_01e028b4d2_0.get()
        local_t2p_l773_25a2d54c13_1 = local_t2p_l773_25a2d54c13_1._value if not local_t2p_l773_25a2d54c13_1._state else local_t2p_l773_25a2d54c13_1.get()
        local_t2p_l774_f1bfee5ad1_2 = local_t2p_l774_f1bfee5ad1_2._value if not local_t2p_l774_f1bfee5ad1_2._state else local_t2p_l774_f1bfee5ad1_2.get()
        local_t2p_l775_706758f197_3 = local_t2p_l775_706758f197_3._value if not local_t2p_l775_706758f197_3._state else local_t2p_l775_706758f197_3.get()
        local_t2p_l776_8a3d472d54_4 = local_t2p_l776_8a3d472d54_4._value if not local_t2p_l776_8a3d472d54_4._state else local_t2p_l776_8a3d472d54_4.get()
        local_t2p_l777_73013fae5a_5 = local_t2p_l777_73013fae5a_5._value if not local_t2p_l777_73013fae5a_5._state else local_t2p_l777_73013fae5a_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55, unit_285ef597c7ac, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_30a9125f55 = True
    try:
        value_7 = local_t2p_l777_73013fae5a_5
        value_8 = local_t2p_l773_25a2d54c13_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_9, True)
        value_11 = local_t2p_l777_73013fae5a_5
        value_12 = local_t2p_l772_01e028b4d2_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l773_25a2d54c13_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l774_f1bfee5ad1_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l775_706758f197_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l776_8a3d472d54_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                value_32 = capture4._value if not capture4._state else capture4.get()
                value_33 = _Cell(value_32)
                return value_22(value_25, value_27, value_29, value_31, value_33)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464(state, local_t2p_l784_c1f4f6aa18_0, local_t2p_l785_e1d90031cb_1, local_t2p_l786_6ad99cade3_2, local_t2p_l787_046bc2e8f1_3, local_t2p_l788_cc7389185a_4, local_t2p_l789_b9b5eeef75_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464"
    if not _by_value:
        local_t2p_l784_c1f4f6aa18_0 = local_t2p_l784_c1f4f6aa18_0._value if not local_t2p_l784_c1f4f6aa18_0._state else local_t2p_l784_c1f4f6aa18_0.get()
        local_t2p_l785_e1d90031cb_1 = local_t2p_l785_e1d90031cb_1._value if not local_t2p_l785_e1d90031cb_1._state else local_t2p_l785_e1d90031cb_1.get()
        local_t2p_l786_6ad99cade3_2 = local_t2p_l786_6ad99cade3_2._value if not local_t2p_l786_6ad99cade3_2._state else local_t2p_l786_6ad99cade3_2.get()
        local_t2p_l787_046bc2e8f1_3 = local_t2p_l787_046bc2e8f1_3._value if not local_t2p_l787_046bc2e8f1_3._state else local_t2p_l787_046bc2e8f1_3.get()
        local_t2p_l788_cc7389185a_4 = local_t2p_l788_cc7389185a_4._value if not local_t2p_l788_cc7389185a_4._state else local_t2p_l788_cc7389185a_4.get()
        local_t2p_l789_b9b5eeef75_5 = local_t2p_l789_b9b5eeef75_5._value if not local_t2p_l789_b9b5eeef75_5._state else local_t2p_l789_b9b5eeef75_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464, unit_4389df72674e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bf48bbf464 = True
    try:
        value_7 = local_t2p_l789_b9b5eeef75_5
        value_8 = local_t2p_l789_b9b5eeef75_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = local_t2p_l784_c1f4f6aa18_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l785_e1d90031cb_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l786_6ad99cade3_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l787_046bc2e8f1_3
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l788_cc7389185a_4
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                value_30 = capture4._value if not capture4._state else capture4.get()
                value_31 = _Cell(value_30)
                return value_20(value_23, value_25, value_27, value_29, value_31)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_2a963d87ff), (state, capture0, capture1, capture2, capture3, capture4,))
        value_32 = value_20(value_11, value_13, value_15, value_17, value_19)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_7, value_9, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5 = False
def fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_tree_ts_ModuleN_e331663224
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
