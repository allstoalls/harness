# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4, unit_129ce135bd01
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4:
        from harness._translated.units.vendor.cordis.src import service_63c5c67b13 as unit_129ce135bd01
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1610__9d5f2a0b9d = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_1610__9d5f2a0b9d(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4, local_t2p_l114_c1b047f1d0_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_1610__9d5f2a0b9d"
    if not _by_value:
        local_t2p_l112_d2555c70f0_3 = local_t2p_l112_d2555c70f0_3._value if not local_t2p_l112_d2555c70f0_3._state else local_t2p_l112_d2555c70f0_3.get()
        local_t2p_l113_2af19f2002_4 = local_t2p_l113_2af19f2002_4._value if not local_t2p_l113_2af19f2002_4._state else local_t2p_l113_2af19f2002_4.get()
        local_t2p_l114_c1b047f1d0_5 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1610__9d5f2a0b9d, unit_276400ce220d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1610__9d5f2a0b9d:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1610__9d5f2a0b9d = True
    try:
        value_7 = state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, "Logger", True)
        local_t2p_l115_7d3eede67d_8 = value_8
        value_10 = local_t2p_l115_7d3eede67d_8
        value_11 = "color"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l116_1b5eaeac14_13 = value_13
        value_15 = local_t2p_l115_7d3eede67d_8
        value_16 = local_t2p_l116_1b5eaeac14_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l117_eddef7ff3e_17 = value_17
        value_19 = local_t2p_l117_eddef7ff3e_17
        value_20 = local_t2p_l115_7d3eede67d_8
        value_21 = local_t2p_l116_1b5eaeac14_13
        value_22 = local_t2p_l113_2af19f2002_4
        value_23 = _Cell(value_22)
        value_24 = state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_24, "Logger", True)
        local_t2p_l118_0f6ac37989_25 = value_25
        value_27 = local_t2p_l118_0f6ac37989_25
        value_28 = "code"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l119_ee62bc8e3f_30 = value_30
        value_32 = local_t2p_l118_0f6ac37989_25
        value_33 = local_t2p_l119_ee62bc8e3f_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l120_83e9545801_34 = value_34
        value_36 = local_t2p_l120_83e9545801_34
        value_37 = local_t2p_l118_0f6ac37989_25
        value_38 = local_t2p_l119_ee62bc8e3f_30
        value_39 = local_t2p_l114_c1b047f1d0_5
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "name", True)
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l113_2af19f2002_4
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "colors", True)
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_41, value_44], 2)
        local_t2p_l121_e79894b9e9_45 = _Cell(value_45)
        value_47 = local_t2p_l121_e79894b9e9_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_48, True)
        value_50 = value_49
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l112_d2555c70f0_3
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_23, value_51, value_53], 3)
        local_t2p_l122_6062ad4e09_54 = _Cell(value_54)
        value_56 = local_t2p_l122_6062ad4e09_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_57, True)
        value_59 = value_58
        return value_59
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4080__ae52c46497 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_4080__ae52c46497(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4, local_t2p_l193_447a231ebb_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_4080__ae52c46497"
    if not _by_value:
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
        local_t2p_l193_447a231ebb_5 = local_t2p_l193_447a231ebb_5._value if not local_t2p_l193_447a231ebb_5._state else local_t2p_l193_447a231ebb_5.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4080__ae52c46497, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4080__ae52c46497:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4080__ae52c46497 = True
    try:
        value_7 = local_t2p_l193_447a231ebb_5
        local_t2p_l194_cfeac37c04_7 = value_7
        value_9 = local_t2p_l194_cfeac37c04_7
        value_10 = "slice"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l195_c327a541d6_12 = value_12
        value_14 = local_t2p_l194_cfeac37c04_7
        value_15 = local_t2p_l195_c327a541d6_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l196_c7afb23433_16 = value_16
        value_18 = local_t2p_l196_c7afb23433_16
        value_19 = local_t2p_l194_cfeac37c04_7
        value_20 = local_t2p_l195_c327a541d6_12
        value_21 = 0.0
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l189_8a5c294126_1
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_23, value_26], 2)
        local_t2p_l197_205f8a75d2_27 = _Cell(value_27)
        value_29 = local_t2p_l197_205f8a75d2_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_30, True)
        value_32 = value_31
        value_33 = local_t2p_l193_447a231ebb_5
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "length", True)
        value_35 = local_t2p_l189_8a5c294126_1
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_34, value_36, "Gt", True)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        if value_40:
            value_42 = "..."
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
            value_41 = value_43
        else:
            value_44 = ""
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            value_41 = value_45
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_32, value_41, True)
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a = False
def fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_e6dad9da0a = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_logger_ts_c256_5679____35e8d341b7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
