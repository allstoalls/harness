# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26 = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_f170313c26 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5 = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5, unit_74c57addc6ff
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5:
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_4dd98c63b5 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b"
    if not _by_value:
        local_t2p_l97_710aa6b62f_1 = local_t2p_l97_710aa6b62f_1._value if not local_t2p_l97_710aa6b62f_1._state else local_t2p_l97_710aa6b62f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_8cb0bbde8b = True
    try:
        value_3 = local_t2p_l97_710aa6b62f_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_0 = local_t2p_l114_c1b047f1d0_0._value if not local_t2p_l114_c1b047f1d0_0._state else local_t2p_l114_c1b047f1d0_0.get()
        local_t2p_l115_7d3eede67d_1 = local_t2p_l115_7d3eede67d_1._value if not local_t2p_l115_7d3eede67d_1._state else local_t2p_l115_7d3eede67d_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68, unit_76d469c7caf5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_e6e0aaac68 = True
    try:
        value_3 = local_t2p_l115_7d3eede67d_1
        value_4 = local_t2p_l115_7d3eede67d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_3582", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l115_7d3eede67d_1
        value_8 = local_t2p_l114_c1b047f1d0_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0"
    if not _by_value:
        local_t2p_l193_447a231ebb_0 = local_t2p_l193_447a231ebb_0._value if not local_t2p_l193_447a231ebb_0._state else local_t2p_l193_447a231ebb_0.get()
        local_t2p_l194_cfeac37c04_1 = local_t2p_l194_cfeac37c04_1._value if not local_t2p_l194_cfeac37c04_1._state else local_t2p_l194_cfeac37c04_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0, unit_1aaeea0ca1e1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_28bd37fdb0 = True
    try:
        value_3 = local_t2p_l194_cfeac37c04_1
        value_4 = local_t2p_l194_cfeac37c04_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l195_c327a541d6_5 = value_5
        value_7 = local_t2p_l195_c327a541d6_5
        value_8 = "getTasks"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l196_c7afb23433_10 = value_10
        value_12 = local_t2p_l195_c327a541d6_5
        value_13 = local_t2p_l196_c7afb23433_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l197_205f8a75d2_14 = value_14
        value_16 = local_t2p_l197_205f8a75d2_14
        value_17 = local_t2p_l195_c327a541d6_5
        value_18 = local_t2p_l196_c7afb23433_10
        value_19 = _Vector([], 0)
        local_t2p_l198_da5bf2b888_19 = _Cell(value_19)
        value_21 = local_t2p_l198_da5bf2b888_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_24, True)
        value_26 = local_t2p_l194_cfeac37c04_1
        value_27 = local_t2p_l193_447a231ebb_0
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232(state, capture0, _Cell(argument1))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd"
    if not _by_value:
        local_t2p_l370_2b87c65c33_0 = local_t2p_l370_2b87c65c33_0._value if not local_t2p_l370_2b87c65c33_0._state else local_t2p_l370_2b87c65c33_0.get()
        local_t2p_l371_6ecd3c440e_1 = local_t2p_l371_6ecd3c440e_1._value if not local_t2p_l371_6ecd3c440e_1._state else local_t2p_l371_6ecd3c440e_1.get()
        local_t2p_l372_e9c71ca793_2 = local_t2p_l372_e9c71ca793_2._value if not local_t2p_l372_e9c71ca793_2._state else local_t2p_l372_e9c71ca793_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd, unit_51fda80c043a, unit_76d469c7caf5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_4b8aaa24cd = True
    try:
        value_4 = local_t2p_l370_2b87c65c33_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l371_6ecd3c440e_1
        value_7 = local_t2p_l372_e9c71ca793_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_met_14ca6aa1b0(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1(state, local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1"
    if not _by_value:
        local_t2p_l374_9ec5c4477e_1 = local_t2p_l374_9ec5c4477e_1._value if not local_t2p_l374_9ec5c4477e_1._state else local_t2p_l374_9ec5c4477e_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e955f7b0f1 = True
    try:
        value_3 = local_t2p_l374_9ec5c4477e_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249(state, local_t2p_l451_be64301109_0, local_t2p_l452_bb5b1c697e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249"
    if not _by_value:
        local_t2p_l451_be64301109_0 = local_t2p_l451_be64301109_0._value if not local_t2p_l451_be64301109_0._state else local_t2p_l451_be64301109_0.get()
        local_t2p_l452_bb5b1c697e_1 = local_t2p_l452_bb5b1c697e_1._value if not local_t2p_l452_bb5b1c697e_1._state else local_t2p_l452_bb5b1c697e_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249, unit_4d89f1d7a209, unit_a28d0c353178, unit_b3bec980459e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4d0d5d1249 = True
    try:
        value_3 = local_t2p_l452_bb5b1c697e_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "entry_6397", True)
        local_t2p_l453_89415d9cf4_4 = value_4
        value_6 = "parent"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l454_5c168e2a85_7 = value_7
        value_9 = local_t2p_l452_bb5b1c697e_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "target_6693", True)
        local_t2p_l455_0676711305_10 = value_10
        value_12 = local_t2p_l453_89415d9cf4_4
        value_13 = local_t2p_l454_5c168e2a85_7
        value_14 = local_t2p_l455_0676711305_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l455_0676711305_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l452_bb5b1c697e_1
        value_20 = local_t2p_l451_be64301109_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_70b4b8253f), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6(state, local_t2p_l645_e74e9d1d11_0, local_t2p_l646_9f9576e58c_1, local_t2p_l647_f7fab69391_2, local_t2p_l648_ad779565a6_3, local_t2p_l649_05842a0753_4, local_t2p_l650_18d74559bc_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6"
    if not _by_value:
        local_t2p_l645_e74e9d1d11_0 = local_t2p_l645_e74e9d1d11_0._value if not local_t2p_l645_e74e9d1d11_0._state else local_t2p_l645_e74e9d1d11_0.get()
        local_t2p_l646_9f9576e58c_1 = local_t2p_l646_9f9576e58c_1._value if not local_t2p_l646_9f9576e58c_1._state else local_t2p_l646_9f9576e58c_1.get()
        local_t2p_l647_f7fab69391_2 = local_t2p_l647_f7fab69391_2._value if not local_t2p_l647_f7fab69391_2._state else local_t2p_l647_f7fab69391_2.get()
        local_t2p_l648_ad779565a6_3 = local_t2p_l648_ad779565a6_3._value if not local_t2p_l648_ad779565a6_3._state else local_t2p_l648_ad779565a6_3.get()
        local_t2p_l649_05842a0753_4 = local_t2p_l649_05842a0753_4._value if not local_t2p_l649_05842a0753_4._state else local_t2p_l649_05842a0753_4.get()
        local_t2p_l650_18d74559bc_5 = local_t2p_l650_18d74559bc_5._value if not local_t2p_l650_18d74559bc_5._state else local_t2p_l650_18d74559bc_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6, unit_02e8c38ac988, unit_a28d0c353178, unit_a3f5c78ce292, unit_b3bec980459e, unit_d8d0bbb06088
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6 = True
    try:
        value_7 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_7, "vendor/loader/src/config/tree.ts", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "url", True)
        local_t2p_l651_34cfb1359f_9 = value_9
        value_11 = local_t2p_l647_f7fab69391_2
        value_12 = local_t2p_l651_34cfb1359f_9
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_12, True)
        value_14 = local_t2p_l651_34cfb1359f_9
        value_15 = value_14
        value_16 = value_15
        value_17 = local_t2p_l650_18d74559bc_5
        value_18 = local_t2p_l645_e74e9d1d11_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l646_9f9576e58c_1
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l647_f7fab69391_2
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l648_ad779565a6_3
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l649_05842a0753_4
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture1._value if not capture1._state else capture1.get()
                value_33 = _Cell(value_32)
                value_34 = capture2._value if not capture2._state else capture2.get()
                value_35 = _Cell(value_34)
                value_36 = capture3._value if not capture3._state else capture3.get()
                value_37 = _Cell(value_36)
                value_38 = capture4._value if not capture4._state else capture4.get()
                value_39 = _Cell(value_38)
                return value_28(value_31, value_33, value_35, value_37, value_39)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_f705ab3ce6), (state, capture0, capture1, capture2, capture3, capture4,))
        value_40 = value_28(value_19, value_21, value_23, value_25, value_27)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d(state, local_t2p_l672_cebd02ed0f_0, local_t2p_l673_c96414d41c_1, local_t2p_l674_d1ce2788bf_2, local_t2p_l675_4094721b58_3, local_t2p_l676_0cbaeab165_4, local_t2p_l677_94601467aa_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d"
    if not _by_value:
        local_t2p_l672_cebd02ed0f_0 = local_t2p_l672_cebd02ed0f_0._value if not local_t2p_l672_cebd02ed0f_0._state else local_t2p_l672_cebd02ed0f_0.get()
        local_t2p_l673_c96414d41c_1 = local_t2p_l673_c96414d41c_1._value if not local_t2p_l673_c96414d41c_1._state else local_t2p_l673_c96414d41c_1.get()
        local_t2p_l674_d1ce2788bf_2 = local_t2p_l674_d1ce2788bf_2._value if not local_t2p_l674_d1ce2788bf_2._state else local_t2p_l674_d1ce2788bf_2.get()
        local_t2p_l675_4094721b58_3 = local_t2p_l675_4094721b58_3._value if not local_t2p_l675_4094721b58_3._state else local_t2p_l675_4094721b58_3.get()
        local_t2p_l676_0cbaeab165_4 = local_t2p_l676_0cbaeab165_4._value if not local_t2p_l676_0cbaeab165_4._state else local_t2p_l676_0cbaeab165_4.get()
        local_t2p_l677_94601467aa_5 = local_t2p_l677_94601467aa_5._value if not local_t2p_l677_94601467aa_5._state else local_t2p_l677_94601467aa_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d, unit_083d643c8e34, unit_285ef597c7ac, unit_76d469c7caf5, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d:
        from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d = True
    try:
        value_7 = local_t2p_l677_94601467aa_5
        value_8 = local_t2p_l677_94601467aa_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "url_9536", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_11():
            def invoke(argument0, argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_11()
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9), (state, ))
        value_12 = value_11()
        value_13 = unit_083d643c8e34.fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4(state, value_9, value_10, value_12, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_13, True)
        value_15 = local_t2p_l677_94601467aa_5
        value_16 = local_t2p_l672_cebd02ed0f_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l673_c96414d41c_1
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l674_d1ce2788bf_2
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l675_4094721b58_3
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l676_0cbaeab165_4
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                value_30 = capture1._value if not capture1._state else capture1.get()
                value_31 = _Cell(value_30)
                value_32 = capture2._value if not capture2._state else capture2.get()
                value_33 = _Cell(value_32)
                value_34 = capture3._value if not capture3._state else capture3.get()
                value_35 = _Cell(value_34)
                value_36 = capture4._value if not capture4._state else capture4.get()
                value_37 = _Cell(value_36)
                return value_26(value_29, value_31, value_33, value_35, value_37)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37), (state, capture0, capture1, capture2, capture3, capture4,))
        value_38 = value_26(value_17, value_19, value_21, value_23, value_25)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467(state, local_t2p_l803_d977491218_0, local_t2p_l804_35ac0914a3_1, local_t2p_l805_7b21692dbc_2, local_t2p_l806_16615175a1_3, local_t2p_l807_11a7516021_4, local_t2p_l808_fcfd6368a8_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467"
    if not _by_value:
        local_t2p_l803_d977491218_0 = local_t2p_l803_d977491218_0._value if not local_t2p_l803_d977491218_0._state else local_t2p_l803_d977491218_0.get()
        local_t2p_l804_35ac0914a3_1 = local_t2p_l804_35ac0914a3_1._value if not local_t2p_l804_35ac0914a3_1._state else local_t2p_l804_35ac0914a3_1.get()
        local_t2p_l805_7b21692dbc_2 = local_t2p_l805_7b21692dbc_2._value if not local_t2p_l805_7b21692dbc_2._state else local_t2p_l805_7b21692dbc_2.get()
        local_t2p_l806_16615175a1_3 = local_t2p_l806_16615175a1_3._value if not local_t2p_l806_16615175a1_3._state else local_t2p_l806_16615175a1_3.get()
        local_t2p_l807_11a7516021_4 = local_t2p_l807_11a7516021_4._value if not local_t2p_l807_11a7516021_4._state else local_t2p_l807_11a7516021_4.get()
        local_t2p_l808_fcfd6368a8_5 = local_t2p_l808_fcfd6368a8_5._value if not local_t2p_l808_fcfd6368a8_5._state else local_t2p_l808_fcfd6368a8_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467, unit_11f35dc89608, unit_a28d0c353178, unit_a3f5c78ce292, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467 = True
    try:
        value_7 = local_t2p_l808_fcfd6368a8_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_10 = local_t2p_l808_fcfd6368a8_5
            value_11 = local_t2p_l803_d977491218_0
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l804_35ac0914a3_1
            value_14 = _Cell(value_13)
            value_15 = local_t2p_l805_7b21692dbc_2
            value_16 = _Cell(value_15)
            value_17 = local_t2p_l806_16615175a1_3
            value_18 = _Cell(value_17)
            value_19 = local_t2p_l807_11a7516021_4
            value_20 = _Cell(value_19)
            def value_21(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5):
                    return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                def clone():
                    value_22 = capture0._value if not capture0._state else capture0.get()
                    value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                    value_24 = _Cell(value_23)
                    value_25 = capture1._value if not capture1._state else capture1.get()
                    value_26 = _Cell(value_25)
                    value_27 = capture2._value if not capture2._state else capture2.get()
                    value_28 = _Cell(value_27)
                    value_29 = capture3._value if not capture3._state else capture3.get()
                    value_30 = _Cell(value_29)
                    value_31 = capture4._value if not capture4._state else capture4.get()
                    value_32 = _Cell(value_31)
                    return value_21(value_24, value_26, value_28, value_30, value_32)
                return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5), (state, capture0, capture1, capture2, capture3, capture4,))
            value_33 = value_21(value_12, value_14, value_16, value_18, value_20)
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_33, True)
        else:
            value_35 = local_t2p_l808_fcfd6368a8_5
            value_36 = local_t2p_l803_d977491218_0
            value_37 = _Cell(value_36)
            value_38 = local_t2p_l804_35ac0914a3_1
            value_39 = _Cell(value_38)
            value_40 = local_t2p_l805_7b21692dbc_2
            value_41 = _Cell(value_40)
            value_42 = local_t2p_l806_16615175a1_3
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l807_11a7516021_4
            value_45 = _Cell(value_44)
            def value_46(capture0, capture1, capture2, capture3, capture4):
                def invoke(argument5):
                    return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                def clone():
                    value_47 = capture0._value if not capture0._state else capture0.get()
                    value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                    value_49 = _Cell(value_48)
                    value_50 = capture1._value if not capture1._state else capture1.get()
                    value_51 = _Cell(value_50)
                    value_52 = capture2._value if not capture2._state else capture2.get()
                    value_53 = _Cell(value_52)
                    value_54 = capture3._value if not capture3._state else capture3.get()
                    value_55 = _Cell(value_54)
                    value_56 = capture4._value if not capture4._state else capture4.get()
                    value_57 = _Cell(value_56)
                    return value_46(value_49, value_51, value_53, value_55, value_57)
                return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7962b520ae), (state, capture0, capture1, capture2, capture3, capture4,))
            value_58 = value_46(value_37, value_39, value_41, value_43, value_45)
            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_58, True)
        return None
    except _Return as returned:
        return returned.value
