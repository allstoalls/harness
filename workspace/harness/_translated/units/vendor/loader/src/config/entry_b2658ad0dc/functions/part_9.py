# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf"
    if not _by_value:
        local_t2p_l125_dfc203f750_1 = local_t2p_l125_dfc203f750_1._value if not local_t2p_l125_dfc203f750_1._state else local_t2p_l125_dfc203f750_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf = True
    try:
        value_3 = local_t2p_l125_dfc203f750_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        return value_4
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9"
    if not _by_value:
        local_t2p_l130_57da4bd172_1 = local_t2p_l130_57da4bd172_1._value if not local_t2p_l130_57da4bd172_1._state else local_t2p_l130_57da4bd172_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9, unit_02e8c38ac988, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9 = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "id", True, True)
        local_t2p_l131_8161343142_3 = value_3
        value_5 = local_t2p_l131_8161343142_3
        value_6 = local_t2p_l130_57da4bd172_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "options", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "id", True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_5, value_8, True)
        value_10 = local_t2p_l130_57da4bd172_1
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "parent", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "tree", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "ctx", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "fiber", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "entry", True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = local_t2p_l130_57da4bd172_1
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "parent", True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "tree", True)
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "ctx", True)
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "fiber", True)
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "entry", True)
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "id", True)
            value_24 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
            value_24 = value_24._value if not value_24._state else value_24.get()
            value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_24, "EntryTree", "EntryTree", True)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "sep", True)
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_26, True)
            value_28 = local_t2p_l131_8161343142_3
            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_27, value_29, True)
            local_t2p_l132_5f21fb8a24_30 = value_30
            value_32 = local_t2p_l131_8161343142_3
            value_33 = local_t2p_l132_5f21fb8a24_30
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_32, value_33, True)
            value_35 = local_t2p_l132_5f21fb8a24_30
            value_36 = value_35
            value_37 = value_36
        else:
            pass
        value_38 = local_t2p_l131_8161343142_3
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        return value_39
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_40
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7(state, local_t2p_l180_1b5db7117d_0, local_t2p_l181_d33c509333_1, local_t2p_l182_cadb927072_2, local_t2p_l183_c8ce4b4dfb_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7"
    if not _by_value:
        local_t2p_l180_1b5db7117d_0 = local_t2p_l180_1b5db7117d_0._value if not local_t2p_l180_1b5db7117d_0._state else local_t2p_l180_1b5db7117d_0.get()
        local_t2p_l181_d33c509333_1 = local_t2p_l181_d33c509333_1._value if not local_t2p_l181_d33c509333_1._state else local_t2p_l181_d33c509333_1.get()
        local_t2p_l182_cadb927072_2 = local_t2p_l182_cadb927072_2._value if not local_t2p_l182_cadb927072_2._state else local_t2p_l182_cadb927072_2.get()
        local_t2p_l183_c8ce4b4dfb_3 = local_t2p_l183_c8ce4b4dfb_3._value if not local_t2p_l183_c8ce4b4dfb_3._state else local_t2p_l183_c8ce4b4dfb_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7, unit_2ba5cc3acfc5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ab0870f3d7 = True
    try:
        value_5 = local_t2p_l183_c8ce4b4dfb_3
        value_6 = local_t2p_l183_c8ce4b4dfb_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "fiber_4182", True)
        local_t2p_l184_b59a86a168_7 = value_7
        value_9 = local_t2p_l184_b59a86a168_7
        value_10 = "update"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l185_cf50a3ed13_12 = value_12
        value_14 = local_t2p_l184_b59a86a168_7
        value_15 = local_t2p_l185_cf50a3ed13_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l186_9ff616a9ae_16 = value_16
        value_18 = local_t2p_l186_9ff616a9ae_16
        value_19 = local_t2p_l184_b59a86a168_7
        value_20 = local_t2p_l185_cf50a3ed13_12
        value_21 = local_t2p_l183_c8ce4b4dfb_3
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_21, True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "options", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "config", True)
        value_25 = _Cell(value_24)
        value_26 = True
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_25, value_28], 2)
        local_t2p_l187_a8ac76b31e_29 = _Cell(value_29)
        value_31 = local_t2p_l187_a8ac76b31e_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_32, True)
        value_34 = value_33
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_34, True)
        value_36 = local_t2p_l183_c8ce4b4dfb_3
        value_37 = local_t2p_l180_1b5db7117d_0
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l181_d33c509333_1
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l182_cadb927072_2
        value_42 = _Cell(value_41)
        def value_43(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                return value_43(value_46, value_48, value_50)
            return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17), (state, capture0, capture1, capture2,))
        value_51 = value_43(value_38, value_40, value_42)
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_51, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
        local_t2p_l190_f685e4f0ec_2 = local_t2p_l190_f685e4f0ec_2._value if not local_t2p_l190_f685e4f0ec_2._state else local_t2p_l190_f685e4f0ec_2.get()
        local_t2p_l191_cb775d94fb_3 = local_t2p_l191_cb775d94fb_3._value if not local_t2p_l191_cb775d94fb_3._state else local_t2p_l191_cb775d94fb_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6, unit_5050791fda55, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3984942eb6 = True
    try:
        value_5 = local_t2p_l191_cb775d94fb_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "fiber_4182", True)
        local_t2p_l192_b4c235048b_6 = value_6
        value_8 = local_t2p_l192_b4c235048b_6
        value_9 = "_checkImpl"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l193_447a231ebb_11 = value_11
        value_13 = local_t2p_l192_b4c235048b_6
        value_14 = local_t2p_l193_447a231ebb_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l194_cfeac37c04_15 = value_15
        value_17 = local_t2p_l194_cfeac37c04_15
        value_18 = local_t2p_l192_b4c235048b_6
        value_19 = local_t2p_l193_447a231ebb_11
        value_20 = local_t2p_l191_cb775d94fb_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "name_4230", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l195_c327a541d6_23 = _Cell(value_23)
        value_25 = local_t2p_l195_c327a541d6_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l191_cb775d94fb_3
        value_30 = local_t2p_l188_42f5e9db0d_0
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l189_8a5c294126_1
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l190_f685e4f0ec_2
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _Cell(value_40)
                value_42 = capture2._value if not capture2._state else capture2.get()
                value_43 = _Cell(value_42)
                return value_36(value_39, value_41, value_43)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1), (state, capture0, capture1, capture2,))
        value_44 = value_36(value_31, value_33, value_35)
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_44, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d(state, local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2, local_t2p_l215_d22d0faa12_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d"
    if not _by_value:
        local_t2p_l212_c44a312e45_0 = local_t2p_l212_c44a312e45_0._value if not local_t2p_l212_c44a312e45_0._state else local_t2p_l212_c44a312e45_0.get()
        local_t2p_l213_82c75efeee_1 = local_t2p_l213_82c75efeee_1._value if not local_t2p_l213_82c75efeee_1._state else local_t2p_l213_82c75efeee_1.get()
        local_t2p_l214_0cab2ba1c0_2 = local_t2p_l214_0cab2ba1c0_2._value if not local_t2p_l214_0cab2ba1c0_2._state else local_t2p_l214_0cab2ba1c0_2.get()
        local_t2p_l215_d22d0faa12_3 = local_t2p_l215_d22d0faa12_3._value if not local_t2p_l215_d22d0faa12_3._state else local_t2p_l215_d22d0faa12_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d, unit_51fda80c043a, unit_61a42b034eaa, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d = True
    try:
        value_5 = local_t2p_l215_d22d0faa12_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l216_8c17a7d239_6 = value_6
        value_8 = local_t2p_l216_8c17a7d239_6
        value_9 = "keys"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l217_b4ca42f6f8_11 = value_11
        value_13 = local_t2p_l216_8c17a7d239_6
        value_14 = local_t2p_l217_b4ca42f6f8_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l218_d0778f7314_15 = value_15
        value_17 = local_t2p_l218_d0778f7314_15
        value_18 = local_t2p_l216_8c17a7d239_6
        value_19 = local_t2p_l217_b4ca42f6f8_11
        value_20 = local_t2p_l215_d22d0faa12_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "fiber_4182", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "inject", True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l219_02df5149c4_24 = _Cell(value_24)
        value_26 = local_t2p_l219_02df5149c4_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_27, True)
        value_29 = value_28
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_29, True)
        value_31 = local_t2p_l215_d22d0faa12_3
        value_32 = local_t2p_l212_c44a312e45_0
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l213_82c75efeee_1
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l214_0cab2ba1c0_2
        value_37 = _Cell(value_36)
        def value_38(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                value_41 = _Cell(value_40)
                value_42 = capture1._value if not capture1._state else capture1.get()
                value_43 = _Cell(value_42)
                value_44 = capture2._value if not capture2._state else capture2.get()
                value_45 = _Cell(value_44)
                return value_38(value_41, value_43, value_45)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823), (state, capture0, capture1, capture2,))
        value_46 = value_38(value_33, value_35, value_37)
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_46, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e"
    if not _by_value:
        local_t2p_l277_0aa4415d08_0 = local_t2p_l277_0aa4415d08_0._value if not local_t2p_l277_0aa4415d08_0._state else local_t2p_l277_0aa4415d08_0.get()
        local_t2p_l278_ed361bf816_1 = local_t2p_l278_ed361bf816_1._value if not local_t2p_l278_ed361bf816_1._state else local_t2p_l278_ed361bf816_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e, unit_2ba5cc3acfc5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e = True
    try:
        value_3 = local_t2p_l278_ed361bf816_1
        value_4 = local_t2p_l278_ed361bf816_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "diff_3827", value_5, True)
        value_7 = local_t2p_l278_ed361bf816_1
        value_8 = local_t2p_l277_0aa4415d08_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189(state, local_t2p_l286_8dc26dbca8_0, local_t2p_l287_01dde00aec_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189"
    if not _by_value:
        local_t2p_l287_01dde00aec_1 = local_t2p_l287_01dde00aec_1._value if not local_t2p_l287_01dde00aec_1._state else local_t2p_l287_01dde00aec_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189 = True
    try:
        value_3 = local_t2p_l287_01dde00aec_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec(state, local_t2p_l319_55f9447d0a_0, local_t2p_l320_011cf9de93_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec"
    if not _by_value:
        local_t2p_l319_55f9447d0a_0 = local_t2p_l319_55f9447d0a_0._value if not local_t2p_l319_55f9447d0a_0._state else local_t2p_l319_55f9447d0a_0.get()
        local_t2p_l320_011cf9de93_1 = local_t2p_l320_011cf9de93_1._value if not local_t2p_l320_011cf9de93_1._state else local_t2p_l320_011cf9de93_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec, unit_51fda80c043a, unit_61a42b034eaa, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec = True
    try:
        value_3 = local_t2p_l320_011cf9de93_1
        value_4 = local_t2p_l320_011cf9de93_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l321_fbd27d887b_5 = value_5
        value_7 = local_t2p_l321_fbd27d887b_5
        value_8 = "_patchContext"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l322_de35ee4485_10 = value_10
        value_12 = local_t2p_l321_fbd27d887b_5
        value_13 = local_t2p_l322_de35ee4485_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l323_ed570822ba_14 = value_14
        value_16 = local_t2p_l323_ed570822ba_14
        value_17 = local_t2p_l321_fbd27d887b_5
        value_18 = local_t2p_l322_de35ee4485_10
        value_19 = local_t2p_l320_011cf9de93_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "pending_5658", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l324_b4cf9a5979_22 = _Cell(value_22)
        value_24 = local_t2p_l324_b4cf9a5979_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l320_011cf9de93_1
        value_30 = local_t2p_l319_55f9447d0a_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518(state, local_t2p_l355_f589554cb5_0, local_t2p_l356_bd67c8ae33_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518"
    if not _by_value:
        local_t2p_l355_f589554cb5_0 = local_t2p_l355_f589554cb5_0._value if not local_t2p_l355_f589554cb5_0._state else local_t2p_l355_f589554cb5_0.get()
        local_t2p_l356_bd67c8ae33_1 = local_t2p_l356_bd67c8ae33_1._value if not local_t2p_l356_bd67c8ae33_1._state else local_t2p_l356_bd67c8ae33_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518, unit_a28d0c353178, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_34e0e41518 = True
    try:
        value_3 = local_t2p_l356_bd67c8ae33_1
        value_4 = local_t2p_l356_bd67c8ae33_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "volatileOnly_5316", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l356_bd67c8ae33_1
        value_8 = local_t2p_l355_f589554cb5_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_5e7dfd515a), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d"
    if not _by_value:
        local_t2p_l454_5c168e2a85_0 = local_t2p_l454_5c168e2a85_0._value if not local_t2p_l454_5c168e2a85_0._state else local_t2p_l454_5c168e2a85_0.get()
        local_t2p_l455_0676711305_1 = local_t2p_l455_0676711305_1._value if not local_t2p_l455_0676711305_1._state else local_t2p_l455_0676711305_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d, unit_a28d0c353178, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d = True
    try:
        value_3 = local_t2p_l455_0676711305_1
        value_4 = local_t2p_l455_0676711305_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "create_4597", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l455_0676711305_1
        value_8 = local_t2p_l454_5c168e2a85_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_15a3e8e309), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e(state, local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e"
    if not _by_value:
        local_t2p_l481_b96326ab50_0 = local_t2p_l481_b96326ab50_0._value if not local_t2p_l481_b96326ab50_0._state else local_t2p_l481_b96326ab50_0.get()
        local_t2p_l482_951451dd01_1 = local_t2p_l482_951451dd01_1._value if not local_t2p_l482_951451dd01_1._state else local_t2p_l482_951451dd01_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e, unit_a28d0c353178, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e = True
    try:
        value_3 = local_t2p_l482_951451dd01_1
        value_4 = local_t2p_l482_951451dd01_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:4565:4595:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l482_951451dd01_1
        value_8 = local_t2p_l481_b96326ab50_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_4d1a789604), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_6ce67c5d2d = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_6ce67c5d2d(state, local_t2p_l724_f6c3da6884_0, local_t2p_l725_4c74794d5e_1, local_t2p_l726_e7c44aaf9c_2, local_t2p_l727_e2574c6b2b_3):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_6ce67c5d2d"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_6ce67c5d2d, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_6ce67c5d2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_6ce67c5d2d = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab(state, local_t2p_l835_11a38ffe53_0, local_t2p_l836_70b0063153_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab"
    if not _by_value:
        local_t2p_l835_11a38ffe53_0 = local_t2p_l835_11a38ffe53_0._value if not local_t2p_l835_11a38ffe53_0._state else local_t2p_l835_11a38ffe53_0.get()
        local_t2p_l836_70b0063153_1 = local_t2p_l836_70b0063153_1._value if not local_t2p_l836_70b0063153_1._state else local_t2p_l836_70b0063153_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab, unit_02bafc4f24fa, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ad674ebdab = True
    try:
        value_3 = local_t2p_l836_70b0063153_1
        value_4 = local_t2p_l836_70b0063153_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "loader", True)
        local_t2p_l837_b176fe1916_6 = value_6
        value_8 = local_t2p_l837_b176fe1916_6
        value_9 = "unwrapExports"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l838_d87e7a1018_11 = value_11
        value_13 = local_t2p_l837_b176fe1916_6
        value_14 = local_t2p_l838_d87e7a1018_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l839_a396722b54_15 = value_15
        value_17 = local_t2p_l839_a396722b54_15
        value_18 = local_t2p_l837_b176fe1916_6
        value_19 = local_t2p_l838_d87e7a1018_11
        value_20 = local_t2p_l836_70b0063153_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "moduleNamespace_9633", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l840_306f836722_23 = _Cell(value_23)
        value_25 = local_t2p_l840_306f836722_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_28, True)
        value_30 = local_t2p_l836_70b0063153_1
        value_31 = local_t2p_l835_11a38ffe53_0
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89(state, capture0, _Cell(argument1))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                return value_33(value_35)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89), (state, capture0,))
        value_36 = value_33(value_32)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_36, True)
        return None
    except _Return as returned:
        return returned.value
