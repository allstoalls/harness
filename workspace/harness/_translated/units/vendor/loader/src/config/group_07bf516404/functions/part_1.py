# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef = False
def fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef, unit_a28d0c353178, unit_d9c6204afeab
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_f as unit_d9c6204afeab
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef = True
    try:
        value_3 = local_t2p_l33_2273933e52_1
        value_4 = local_t2p_l33_2273933e52_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l32_adacdc6612_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3, invoke, clone, state._function_code(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_8181145357 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_8181145357(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_8181145357"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8181145357, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8181145357:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8181145357 = True
    try:
        value_3 = local_t2p_l35_b2aa569bbd_1
        value_4 = local_t2p_l35_b2aa569bbd_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_1118", True)
        local_t2p_l36_817f2a98e4_5 = value_5
        value_7 = local_t2p_l36_817f2a98e4_5
        value_8 = "update"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l37_91a9f6584d_10 = value_10
        value_12 = local_t2p_l36_817f2a98e4_5
        value_13 = local_t2p_l37_91a9f6584d_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l38_1ba6fabe56_14 = value_14
        value_16 = local_t2p_l38_1ba6fabe56_14
        value_17 = local_t2p_l36_817f2a98e4_5
        value_18 = local_t2p_l37_91a9f6584d_10
        value_19 = local_t2p_l35_b2aa569bbd_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "options_894", True)
        value_21 = _Cell(value_20)
        value_22 = True
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = True
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_21, value_24, value_27], 3)
        local_t2p_l39_f5e4bdac94_28 = _Cell(value_28)
        value_30 = local_t2p_l39_f5e4bdac94_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_31, True)
        value_33 = value_32
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_33, True)
        value_35 = local_t2p_l35_b2aa569bbd_1
        value_36 = local_t2p_l34_ff37ecc8ca_0
        value_37 = _Cell(value_36)
        def value_38(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef(state, capture0, _Cell(argument1))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                return value_38(value_40)
            return _Function(fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef, invoke, clone, state._function_code(fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef), (state, capture0,))
        value_41 = value_38(value_37)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073, unit_55be0e491afa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_2 as unit_55be0e491afa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073 = True
    try:
        value_3 = local_t2p_l75_8904cfc5f1_1
        value_4 = local_t2p_l75_8904cfc5f1_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "issues_941", value_5, True)
        value_7 = local_t2p_l75_8904cfc5f1_1
        value_8 = local_t2p_l74_dfd2936577_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c, invoke, clone, state._function_code(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0, unit_a28d0c353178, unit_cb71145493b5
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_3 as unit_cb71145493b5
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0 = True
    try:
        value_3 = local_t2p_l205_1523613f66_1
        value_4 = local_t2p_l205_1523613f66_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l204_5d2babe075_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274, invoke, clone, state._function_code(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea = False
def fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea(state, local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, local_t2p_l208_22c452a454_2, local_t2p_l209_724b6680cc_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea"
    if not _by_value:
        local_t2p_l209_724b6680cc_3 = local_t2p_l209_724b6680cc_3._value if not local_t2p_l209_724b6680cc_3._state else local_t2p_l209_724b6680cc_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea = True
    try:
        value_5 = local_t2p_l209_724b6680cc_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61(state, local_t2p_l344_14dfc5db96_0, local_t2p_l345_3f7dd99a61_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61"
    if not _by_value:
        local_t2p_l344_14dfc5db96_0 = local_t2p_l344_14dfc5db96_0._value if not local_t2p_l344_14dfc5db96_0._state else local_t2p_l344_14dfc5db96_0.get()
        local_t2p_l345_3f7dd99a61_1 = local_t2p_l345_3f7dd99a61_1._value if not local_t2p_l345_3f7dd99a61_1._state else local_t2p_l345_3f7dd99a61_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61, unit_22183e80031a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8996efbea591, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61 = True
    try:
        value_3 = local_t2p_l345_3f7dd99a61_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l346_6915abd1f2_4 = value_4
        value_6 = local_t2p_l346_6915abd1f2_4
        value_7 = "fromEntries"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l347_8684e3be51_9 = value_9
        value_11 = local_t2p_l346_6915abd1f2_4
        value_12 = local_t2p_l347_8684e3be51_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l348_5ae7dcd2e8_13 = value_13
        value_15 = local_t2p_l348_5ae7dcd2e8_13
        value_16 = local_t2p_l346_6915abd1f2_4
        value_17 = local_t2p_l347_8684e3be51_9
        value_18 = local_t2p_l345_3f7dd99a61_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "oldConfig_3220", True)
        local_t2p_l349_5e2d6d5316_19 = value_19
        value_21 = local_t2p_l349_5e2d6d5316_19
        value_22 = "map"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l350_8dda48208b_24 = value_24
        value_26 = local_t2p_l349_5e2d6d5316_19
        value_27 = local_t2p_l350_8dda48208b_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l351_b2d5fd1391_28 = value_28
        value_30 = local_t2p_l351_b2d5fd1391_28
        value_31 = local_t2p_l349_5e2d6d5316_19
        value_32 = local_t2p_l350_8dda48208b_24
        value_33 = local_t2p_l344_14dfc5db96_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d, invoke, clone, state._function_code(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d), (state, capture0,))
        value_38 = value_35(value_34)
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_38, True)
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l352_a99d0414e6_41 = _Cell(value_41)
        value_43 = local_t2p_l352_a99d0414e6_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_44, True)
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_47], 1)
        local_t2p_l353_e7ab0aad91_48 = _Cell(value_48)
        value_50 = local_t2p_l353_e7ab0aad91_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_51, True)
        value_53 = value_52
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_53, True)
        value_55 = local_t2p_l345_3f7dd99a61_1
        value_56 = local_t2p_l344_14dfc5db96_0
        value_57 = _Cell(value_56)
        def value_58(capture0):
            def invoke(argument1):
                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1(state, capture0, _Cell(argument1))
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _Cell(value_59)
                return value_58(value_60)
            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1), (state, capture0,))
        value_61 = value_58(value_57)
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_55, value_61, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7 = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7(state, local_t2p_l433_9754cc4ce1_0, local_t2p_l434_82ee72bd7a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7"
    if not _by_value:
        local_t2p_l433_9754cc4ce1_0 = local_t2p_l433_9754cc4ce1_0._value if not local_t2p_l433_9754cc4ce1_0._state else local_t2p_l433_9754cc4ce1_0.get()
        local_t2p_l434_82ee72bd7a_1 = local_t2p_l434_82ee72bd7a_1._value if not local_t2p_l434_82ee72bd7a_1._state else local_t2p_l434_82ee72bd7a_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7, unit_a08a743a62ea, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7 = True
    try:
        value_3 = local_t2p_l434_82ee72bd7a_1
        value_4 = local_t2p_l433_9754cc4ce1_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts__initi_c4dfa43757 = False
def fn_vendor_loader_src_config_group_ts__initi_c4dfa43757(state) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts__initi_c4dfa43757"
    global _linked_fn_vendor_loader_src_config_group_ts__initi_c4dfa43757, unit_4851991deb95, unit_5f1acd6a945c, unit_a08a743a62ea, unit_af0c78dd9a56, unit_d8d0bbb06088, unit_d9c6204afeab, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts__initi_c4dfa43757:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_e as unit_af0c78dd9a56
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_f as unit_d9c6204afeab
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts__initi_c4dfa43757 = True
    try:
        value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299(state)
            def clone():
                return value_2()
            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e(state)
            def clone():
                return value_4()
            return _Function(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e, invoke, clone, state._function_code(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae(state)
            def clone():
                return value_8()
            return _Function(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae, invoke, clone, state._function_code(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca(state)
            def clone():
                return value_10()
            return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/loader/src/config/group.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7 = True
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
