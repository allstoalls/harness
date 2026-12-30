# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a2b07b6e24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a2b07b6e24(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a2b07b6e24"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2b07b6e24, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2b07b6e24:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2b07b6e24 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "internals", False, True)
        local_t2p_l5_b0cb50bf84_5 = value_5
        value_7 = local_t2p_l5_b0cb50bf84_5
        value_8 = local_t2p_l1_135d58562b_0
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "_zod", True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_9, True)
        value_11 = local_t2p_l5_b0cb50bf84_5
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "message", True)
        local_t2p_l6_67104717c4_13 = value_13
        value_15 = local_t2p_l6_67104717c4_13
        value_16 = value_15.tag
        value_17 = value_16 == 0
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l6_67104717c4_13
            value_20 = value_19.tag
            value_21 = value_20 == 1
            value_18 = value_21
        if value_18:
            value_23 = local_t2p_l5_b0cb50bf84_5
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
            local_t2p_l7_cf2c831fd4_24 = value_24
            value_26 = "message"
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
            local_t2p_l8_73d7c64049_27 = value_27
            value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
            local_t2p_l9_48b1474cb7_29 = value_29
            value_31 = local_t2p_l9_48b1474cb7_29
            value_32 = "stringify"
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
            local_t2p_l10_bfb1783f2d_34 = value_34
            value_36 = local_t2p_l9_48b1474cb7_29
            value_37 = local_t2p_l10_bfb1783f2d_34
            value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
            local_t2p_l11_3de17e38ad_38 = value_38
            value_40 = local_t2p_l11_3de17e38ad_38
            value_41 = local_t2p_l9_48b1474cb7_29
            value_42 = local_t2p_l10_bfb1783f2d_34
            value_43 = local_t2p_l5_b0cb50bf84_5
            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "def", True)
            value_46 = _Cell(value_45)
            value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_47 = value_47._value if not value_47._state else value_47.get()
            value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_47, True)
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "jsonStringifyReplacer", True)
            value_50 = _Cell(value_49)
            value_51 = 2.0
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
            value_53 = _Cell(value_52)
            value_54 = _Vector([value_46, value_50, value_53], 3)
            local_t2p_l12_ce5cecb714_54 = _Cell(value_54)
            value_56 = local_t2p_l12_ce5cecb714_54
            value_57 = value_56
            value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_57, True)
            value_59 = value_58
            local_t2p_l13_7c5e0b83ce_59 = value_59
            value_61 = local_t2p_l7_cf2c831fd4_24
            value_62 = local_t2p_l8_73d7c64049_27
            value_63 = local_t2p_l13_7c5e0b83ce_59
            value_64 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_61, value_62, value_63, True, True)
            value_65 = local_t2p_l13_7c5e0b83ce_59
            value_66 = value_65
            value_67 = value_66
            value_22 = value_67
        else:
            value_68 = local_t2p_l6_67104717c4_13
            value_22 = value_68
        value_69 = value_22
        value_70 = local_t2p_l5_b0cb50bf84_5
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "message", True)
        return value_72
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_73
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5e6c8dee01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5e6c8dee01(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5e6c8dee01"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e6c8dee01, unit_5f1acd6a945c, unit_6748c8aed5c7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e6c8dee01:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e6c8dee01 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca = False
def fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca, unit_6748c8aed5c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca:
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ba3dfad863
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6(state, local_t2p_l542_38d677de85_0, local_t2p_l543_2f6cc98940_1, local_t2p_l544_4bfd037262_2, local_t2p_l545_923cc8f8e1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6"
    if not _by_value:
        local_t2p_l542_38d677de85_0 = local_t2p_l542_38d677de85_0._value if not local_t2p_l542_38d677de85_0._state else local_t2p_l542_38d677de85_0.get()
        local_t2p_l543_2f6cc98940_1 = local_t2p_l543_2f6cc98940_1._value if not local_t2p_l543_2f6cc98940_1._state else local_t2p_l543_2f6cc98940_1.get()
        local_t2p_l545_923cc8f8e1_3 = local_t2p_l545_923cc8f8e1_3._value if not local_t2p_l545_923cc8f8e1_3._state else local_t2p_l545_923cc8f8e1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6, unit_50c551cad8c1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_f as unit_50c551cad8c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6 = True
    try:
        value_5 = local_t2p_l543_2f6cc98940_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l545_923cc8f8e1_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l542_38d677de85_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l545_923cc8f8e1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8d15f23b = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf8d15f23b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf8d15f23b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8d15f23b, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8d15f23b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf8d15f23b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_issuesDesc", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
