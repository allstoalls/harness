# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_69650da5d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_69650da5d8(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, local_t2p_l88_53a4f681e3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69650da5d8"
    if not _by_value:
        local_t2p_l88_53a4f681e3_3 = local_t2p_l88_53a4f681e3_3._value if not local_t2p_l88_53a4f681e3_3._state else local_t2p_l88_53a4f681e3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69650da5d8, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69650da5d8:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69650da5d8 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "escapedDelim", False, True)
        local_t2p_l89_8ab40717a2_5 = value_5
        value_7 = local_t2p_l89_8ab40717a2_5
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8, True)
        local_t2p_l90_7eadb0def4_9 = value_9
        value_11 = local_t2p_l90_7eadb0def4_9
        value_12 = "escapeRegex"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l91_73f9084c56_14 = value_14
        value_16 = local_t2p_l90_7eadb0def4_9
        value_17 = local_t2p_l91_73f9084c56_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l92_887e886a3b_18 = value_18
        value_20 = local_t2p_l92_887e886a3b_18
        value_21 = local_t2p_l90_7eadb0def4_9
        value_22 = local_t2p_l91_73f9084c56_14
        value_23 = local_t2p_l88_53a4f681e3_3
        local_t2p_l93_bae8f70828_23 = value_23
        value_25 = local_t2p_l93_bae8f70828_23
        value_26 = value_25.tag
        value_27 = value_26 == 0
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l93_bae8f70828_23
            value_30 = value_29.tag
            value_31 = value_30 == 1
            value_28 = value_31
        if value_28:
            value_33 = ":"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            value_32 = value_34
        else:
            value_35 = local_t2p_l93_bae8f70828_23
            value_32 = value_35
        value_36 = value_32
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_37], 1)
        local_t2p_l94_457d2acd90_38 = _Cell(value_38)
        value_40 = local_t2p_l94_457d2acd90_38
        value_41 = value_40
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_41, True)
        value_43 = value_42
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_43, True)
        value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_46 = "^(?:[0-9A-F]{2}"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = local_t2p_l89_8ab40717a2_5
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_49, True)
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_47, value_50, True)
        value_52 = "){5}[0-9A-F]{2}$|^(?:[0-9a-f]{2}"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = local_t2p_l89_8ab40717a2_5
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_55, True)
        value_57 = "){5}[0-9a-f]{2}$"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_56, value_58, True)
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_53, value_59, True)
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_51, value_60, True)
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_62], 1)
        local_t2p_l95_83189293b8_63 = _Cell(value_63)
        value_65 = local_t2p_l95_83189293b8_63
        value_66 = value_65
        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_45, value_66, True)
        return value_67
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_68
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l121_e79894b9e9_3 = local_t2p_l121_e79894b9e9_3._value if not local_t2p_l121_e79894b9e9_3._state else local_t2p_l121_e79894b9e9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05, unit_51fda80c043a, unit_f897812d1b32
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_9 as unit_f897812d1b32
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05 = True
    try:
        value_5 = local_t2p_l121_e79894b9e9_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l118_0f6ac37989_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l119_ee62bc8e3f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l121_e79894b9e9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_5c34f4d855(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a = False
def fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8b70c589cd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dade082128 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dade082128(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dade082128"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dade082128, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dade082128:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dade082128 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_58ce58ffe8
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2e41fedc91
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10f127c047 = False
def fn____npm_cache_packages_e149b34141797f1bdf_10f127c047(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10f127c047"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10f127c047, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10f127c047:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10f127c047 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lowercase", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
