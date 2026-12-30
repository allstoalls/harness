# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_isAggregateE_3646d2f5ed = False
def fn_vendor_cordis_src_logger_ts_isAggregateE_3646d2f5ed(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_isAggregateE_3646d2f5ed"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_isAggregateE_3646d2f5ed, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_isAggregateE_3646d2f5ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_isAggregateE_3646d2f5ed = True
    try:
        value_5 = local_t2p_l4_683efe3e44_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        local_t2p_l5_b0cb50bf84_9 = value_9
        value_11 = local_t2p_l5_b0cb50bf84_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
            local_t2p_l6_67104717c4_14 = value_14
            value_16 = local_t2p_l6_67104717c4_14
            value_17 = "isArray"
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
            local_t2p_l7_cf2c831fd4_19 = value_19
            value_21 = local_t2p_l6_67104717c4_14
            value_22 = local_t2p_l7_cf2c831fd4_19
            value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
            local_t2p_l8_73d7c64049_23 = value_23
            value_25 = local_t2p_l8_73d7c64049_23
            value_26 = local_t2p_l6_67104717c4_14
            value_27 = local_t2p_l7_cf2c831fd4_19
            value_28 = local_t2p_l4_683efe3e44_3
            value_29 = "errors"
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_28, value_30, True)
            value_32 = _Cell(value_31)
            value_33 = _Vector([value_32], 1)
            local_t2p_l9_48b1474cb7_33 = _Cell(value_33)
            value_35 = local_t2p_l9_48b1474cb7_33
            value_36 = value_35
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_36, True)
            value_38 = value_37
            value_13 = value_38
        else:
            value_39 = local_t2p_l5_b0cb50bf84_9
            value_13 = value_39
        value_40 = value_13
        return value_40
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1400__6ecbeb1ed4 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_1400__6ecbeb1ed4(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, local_t2p_l46_1d7e83e9bb_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_1400__6ecbeb1ed4"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_3 = local_t2p_l46_1d7e83e9bb_3._value if not local_t2p_l46_1d7e83e9bb_3._state else local_t2p_l46_1d7e83e9bb_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1400__6ecbeb1ed4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1400__6ecbeb1ed4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1400__6ecbeb1ed4 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l47_e24738c294_5 = value_5
        value_7 = local_t2p_l47_e24738c294_5
        value_8 = "trunc"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l48_6e13c3f6c3_10 = value_10
        value_12 = local_t2p_l47_e24738c294_5
        value_13 = local_t2p_l48_6e13c3f6c3_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l49_dfa465f779_14 = value_14
        value_16 = local_t2p_l49_dfa465f779_14
        value_17 = local_t2p_l47_e24738c294_5
        value_18 = local_t2p_l48_6e13c3f6c3_10
        value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = local_t2p_l46_1d7e83e9bb_3
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l50_a93244f920_23 = _Cell(value_23)
        value_25 = local_t2p_l50_a93244f920_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_26, "Number", True, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l51_495981ac44_29 = _Cell(value_29)
        value_31 = local_t2p_l51_495981ac44_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_32, True)
        value_34 = value_33
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b = False
def fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
        local_t2p_l87_b8501ed3b0_1 = local_t2p_l87_b8501ed3b0_1._value if not local_t2p_l87_b8501ed3b0_1._state else local_t2p_l87_b8501ed3b0_1.get()
        local_t2p_l89_8ab40717a2_3 = local_t2p_l89_8ab40717a2_3._value if not local_t2p_l89_8ab40717a2_3._state else local_t2p_l89_8ab40717a2_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b, unit_51fda80c043a, unit_f304cd9df45a
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_5 as unit_f304cd9df45a
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b = True
    try:
        value_5 = local_t2p_l89_8ab40717a2_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l86_e42fdd540d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l87_b8501ed3b0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l89_8ab40717a2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f304cd9df45a.fn_vendor_cordis_src_logger_ts_t2p_fn_1517__50d1beb120(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1595__b4779f8d3d = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_1595__b4779f8d3d(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_1595__b4779f8d3d"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1595__b4779f8d3d, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1595__b4779f8d3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1595__b4779f8d3d = True
    _leaf_result = None
    value_4 = ""
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
    _leaf_result = value_5
    return _leaf_result

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_db6b592797 = False
def fn_vendor_cordis_src_logger_ts_t2p_method_2_db6b592797(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, local_t2p_l132_5f21fb8a24_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_2_db6b592797"
    if not _by_value:
        local_t2p_l129_56603719a4_2 = local_t2p_l129_56603719a4_2._value if not local_t2p_l129_56603719a4_2._state else local_t2p_l129_56603719a4_2.get()
        local_t2p_l130_57da4bd172_3 = local_t2p_l130_57da4bd172_3._value if not local_t2p_l130_57da4bd172_3._state else local_t2p_l130_57da4bd172_3.get()
        local_t2p_l131_8161343142_4 = local_t2p_l131_8161343142_4._value if not local_t2p_l131_8161343142_4._state else local_t2p_l131_8161343142_4.get()
        local_t2p_l132_5f21fb8a24_5 = local_t2p_l132_5f21fb8a24_5._value if not local_t2p_l132_5f21fb8a24_5._state else local_t2p_l132_5f21fb8a24_5.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_db6b592797, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_db6b592797:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_2_db6b592797 = True
    try:
        value_7 = local_t2p_l132_5f21fb8a24_5
        local_t2p_l133_93c8fd8dd5_7 = value_7
        value_9 = local_t2p_l133_93c8fd8dd5_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = ""
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_12 = value_14
        else:
            value_15 = local_t2p_l133_93c8fd8dd5_7
            value_12 = value_15
        value_16 = value_12
        local_t2p_l134_a802cd0be7_16 = value_16
        value_18 = local_t2p_l129_56603719a4_2
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "colors", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        value_21 = not (value_20)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = ""
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
            value_27 = local_t2p_l131_8161343142_4
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_26, value_27, True)
            return value_28
        else:
            pass
        value_29 = "\u001b[3"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = local_t2p_l130_57da4bd172_3
        value_32 = 8.0
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
        value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_31, value_33, "Lt", True)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_39 = local_t2p_l130_57da4bd172_3
            value_38 = value_39
        else:
            value_40 = "8;5;"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = local_t2p_l130_57da4bd172_3
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_41, value_42, True)
            value_38 = value_43
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_38, True)
        value_45 = ""
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_44, value_46, True)
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_30, value_47, True)
        value_49 = local_t2p_l129_56603719a4_2
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "colors", True)
        value_51 = 2.0
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
        value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_50, value_52, "Ge", True)
        value_54 = value_53
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
        if value_56:
            value_58 = local_t2p_l134_a802cd0be7_16
            value_57 = value_58
        else:
            value_59 = ""
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            value_57 = value_60
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_57, True)
        value_62 = "m"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_61, value_63, True)
        value_65 = local_t2p_l131_8161343142_4
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_65, True)
        value_67 = "\u001b[0m"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_66, value_68, True)
        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_64, value_69, True)
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_48, value_70, True)
        return value_71
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d = False
def fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d(state, local_t2p_l180_1b5db7117d_0, local_t2p_l181_d33c509333_1, local_t2p_l182_cadb927072_2, local_t2p_l183_c8ce4b4dfb_3, local_t2p_l184_b59a86a168_4, local_t2p_l185_cf50a3ed13_5, local_t2p_l186_9ff616a9ae_6, local_t2p_l187_a8ac76b31e_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d"
    if not _by_value:
        local_t2p_l180_1b5db7117d_0 = local_t2p_l180_1b5db7117d_0._value if not local_t2p_l180_1b5db7117d_0._state else local_t2p_l180_1b5db7117d_0.get()
        local_t2p_l181_d33c509333_1 = local_t2p_l181_d33c509333_1._value if not local_t2p_l181_d33c509333_1._state else local_t2p_l181_d33c509333_1.get()
        local_t2p_l182_cadb927072_2 = local_t2p_l182_cadb927072_2._value if not local_t2p_l182_cadb927072_2._state else local_t2p_l182_cadb927072_2.get()
        local_t2p_l183_c8ce4b4dfb_3 = local_t2p_l183_c8ce4b4dfb_3._value if not local_t2p_l183_c8ce4b4dfb_3._state else local_t2p_l183_c8ce4b4dfb_3.get()
        local_t2p_l184_b59a86a168_4 = local_t2p_l184_b59a86a168_4._value if not local_t2p_l184_b59a86a168_4._state else local_t2p_l184_b59a86a168_4.get()
        local_t2p_l185_cf50a3ed13_5 = local_t2p_l185_cf50a3ed13_5._value if not local_t2p_l185_cf50a3ed13_5._state else local_t2p_l185_cf50a3ed13_5.get()
        local_t2p_l187_a8ac76b31e_7 = local_t2p_l187_a8ac76b31e_7._value if not local_t2p_l187_a8ac76b31e_7._state else local_t2p_l187_a8ac76b31e_7.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d, unit_51fda80c043a, unit_f304cd9df45a
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_5 as unit_f304cd9df45a
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_346_0baf375a6d = True
    try:
        value_9 = local_t2p_l180_1b5db7117d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l181_d33c509333_1
        value_12 = local_t2p_l182_cadb927072_2
        value_13 = local_t2p_l183_c8ce4b4dfb_3
        value_14 = local_t2p_l187_a8ac76b31e_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l184_b59a86a168_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l185_cf50a3ed13_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l187_a8ac76b31e_7
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 0.0, True)
        value_22 = local_t2p_l187_a8ac76b31e_7
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 1.0, True)
        value_24 = unit_f304cd9df45a.fn_vendor_cordis_src_logger_ts_t2p_fn_3467__ba41022883(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2, local_t2p_l201_6cec617665_3, local_t2p_l202_29620d5fd4_4, local_t2p_l203_4e0e49947a_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813"
    if not _by_value:
        local_t2p_l198_da5bf2b888_0 = local_t2p_l198_da5bf2b888_0._value if not local_t2p_l198_da5bf2b888_0._state else local_t2p_l198_da5bf2b888_0.get()
        local_t2p_l199_7c77063e68_1 = local_t2p_l199_7c77063e68_1._value if not local_t2p_l199_7c77063e68_1._state else local_t2p_l199_7c77063e68_1.get()
        local_t2p_l200_41909c15b8_2 = local_t2p_l200_41909c15b8_2._value if not local_t2p_l200_41909c15b8_2._state else local_t2p_l200_41909c15b8_2.get()
        local_t2p_l201_6cec617665_3 = local_t2p_l201_6cec617665_3._value if not local_t2p_l201_6cec617665_3._state else local_t2p_l201_6cec617665_3.get()
        local_t2p_l203_4e0e49947a_5 = local_t2p_l203_4e0e49947a_5._value if not local_t2p_l203_4e0e49947a_5._state else local_t2p_l203_4e0e49947a_5.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813, unit_51fda80c043a, unit_e95ef6fe38c5
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_b as unit_e95ef6fe38c5
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_408_f61ca0a813 = True
    try:
        value_7 = local_t2p_l198_da5bf2b888_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l199_7c77063e68_1
        value_10 = local_t2p_l203_4e0e49947a_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l200_41909c15b8_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l201_6cec617665_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l203_4e0e49947a_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_fn_4080__ae52c46497(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_252_cdc4921010 = False
def fn_vendor_cordis_src_logger_ts_t2p_ctor_252_cdc4921010(state, local_t2p_l351_b2d5fd1391_0, local_t2p_l352_a99d0414e6_1, local_t2p_l353_e7ab0aad91_2, local_t2p_l354_3cc7795cc5_3, local_t2p_l355_f589554cb5_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_ctor_252_cdc4921010"
    if not _by_value:
        local_t2p_l352_a99d0414e6_1 = local_t2p_l352_a99d0414e6_1._value if not local_t2p_l352_a99d0414e6_1._state else local_t2p_l352_a99d0414e6_1.get()
        local_t2p_l353_e7ab0aad91_2 = local_t2p_l353_e7ab0aad91_2._value if not local_t2p_l353_e7ab0aad91_2._state else local_t2p_l353_e7ab0aad91_2.get()
        local_t2p_l354_3cc7795cc5_3 = local_t2p_l354_3cc7795cc5_3._value if not local_t2p_l354_3cc7795cc5_3._state else local_t2p_l354_3cc7795cc5_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_252_cdc4921010, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_252_cdc4921010:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_ctor_252_cdc4921010 = True
    try:
        value_6 = local_t2p_l352_a99d0414e6_1
        value_7 = local_t2p_l354_3cc7795cc5_3
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_6, "service", value_7, True)
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l356_bd67c8ae33_9 = value_9
        value_11 = local_t2p_l356_bd67c8ae33_9
        value_12 = "assign"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l357_942e417ea2_14 = value_14
        value_16 = local_t2p_l356_bd67c8ae33_9
        value_17 = local_t2p_l357_942e417ea2_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l358_0a0b7adb78_18 = value_18
        value_20 = local_t2p_l358_0a0b7adb78_18
        value_21 = local_t2p_l356_bd67c8ae33_9
        value_22 = local_t2p_l357_942e417ea2_14
        value_23 = local_t2p_l352_a99d0414e6_1
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l353_e7ab0aad91_2
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l359_4d42653e51_27 = _Cell(value_27)
        value_29 = local_t2p_l359_4d42653e51_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_30, True)
        value_32 = value_31
        value_33 = local_t2p_l352_a99d0414e6_1
        local_t2p_l360_0fb3d2e78f_33 = value_33
        value_35 = "error"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        local_t2p_l361_5f6d7b4964_36 = value_36
        value_38 = local_t2p_l352_a99d0414e6_1
        local_t2p_l362_879b73cb89_38 = value_38
        value_40 = local_t2p_l362_879b73cb89_38
        value_41 = "_method"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l363_609a962c3d_43 = value_43
        value_45 = local_t2p_l362_879b73cb89_38
        value_46 = local_t2p_l363_609a962c3d_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l364_986e6144f4_47 = value_47
        value_49 = local_t2p_l364_986e6144f4_47
        value_50 = local_t2p_l362_879b73cb89_38
        value_51 = local_t2p_l363_609a962c3d_43
        value_52 = "error"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = _Cell(value_53)
        value_55 = 0.0
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_54, value_57], 2)
        local_t2p_l365_dc11485d25_58 = _Cell(value_58)
        value_60 = local_t2p_l365_dc11485d25_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_61, True)
        value_63 = value_62
        local_t2p_l366_a68c10f84e_63 = value_63
        value_65 = local_t2p_l360_0fb3d2e78f_33
        value_66 = local_t2p_l361_5f6d7b4964_36
        value_67 = local_t2p_l366_a68c10f84e_63
        value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_65, value_66, value_67, True, True)
        value_69 = local_t2p_l366_a68c10f84e_63
        value_70 = value_69
        value_71 = value_70
        value_72 = local_t2p_l352_a99d0414e6_1
        local_t2p_l367_14d9630820_72 = value_72
        value_74 = "info"
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        local_t2p_l368_362cc58a57_75 = value_75
        value_77 = local_t2p_l352_a99d0414e6_1
        local_t2p_l369_94f30f14f9_77 = value_77
        value_79 = local_t2p_l369_94f30f14f9_77
        value_80 = "_method"
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_79, value_81, True)
        local_t2p_l370_2b87c65c33_82 = value_82
        value_84 = local_t2p_l369_94f30f14f9_77
        value_85 = local_t2p_l370_2b87c65c33_82
        value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_84, value_85, True)
        local_t2p_l371_6ecd3c440e_86 = value_86
        value_88 = local_t2p_l371_6ecd3c440e_86
        value_89 = local_t2p_l369_94f30f14f9_77
        value_90 = local_t2p_l370_2b87c65c33_82
        value_91 = "info"
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
        value_93 = _Cell(value_92)
        value_94 = 2.0
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_94,))
        value_96 = _Cell(value_95)
        value_97 = _Vector([value_93, value_96], 2)
        local_t2p_l372_e9c71ca793_97 = _Cell(value_97)
        value_99 = local_t2p_l372_e9c71ca793_97
        value_100 = value_99
        value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_88, value_89, value_90, value_100, True)
        value_102 = value_101
        local_t2p_l373_fd1ef3ff75_102 = value_102
        value_104 = local_t2p_l367_14d9630820_72
        value_105 = local_t2p_l368_362cc58a57_75
        value_106 = local_t2p_l373_fd1ef3ff75_102
        value_107 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_104, value_105, value_106, True, True)
        value_108 = local_t2p_l373_fd1ef3ff75_102
        value_109 = value_108
        value_110 = value_109
        value_111 = local_t2p_l352_a99d0414e6_1
        local_t2p_l374_9ec5c4477e_111 = value_111
        value_113 = "warn"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        local_t2p_l375_d66d67585e_114 = value_114
        value_116 = local_t2p_l352_a99d0414e6_1
        local_t2p_l376_fb16f85676_116 = value_116
        value_118 = local_t2p_l376_fb16f85676_116
        value_119 = "_method"
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
        value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_118, value_120, True)
        local_t2p_l377_3c3776ac74_121 = value_121
        value_123 = local_t2p_l376_fb16f85676_116
        value_124 = local_t2p_l377_3c3776ac74_121
        value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_123, value_124, True)
        local_t2p_l378_4cbf8bf8ea_125 = value_125
        value_127 = local_t2p_l378_4cbf8bf8ea_125
        value_128 = local_t2p_l376_fb16f85676_116
        value_129 = local_t2p_l377_3c3776ac74_121
        value_130 = "warn"
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
        value_132 = _Cell(value_131)
        value_133 = 1.0
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_133,))
        value_135 = _Cell(value_134)
        value_136 = _Vector([value_132, value_135], 2)
        local_t2p_l379_bc5cb47596_136 = _Cell(value_136)
        value_138 = local_t2p_l379_bc5cb47596_136
        value_139 = value_138
        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_127, value_128, value_129, value_139, True)
        value_141 = value_140
        local_t2p_l380_2a14d53fa9_141 = value_141
        value_143 = local_t2p_l374_9ec5c4477e_111
        value_144 = local_t2p_l375_d66d67585e_114
        value_145 = local_t2p_l380_2a14d53fa9_141
        value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_143, value_144, value_145, True, True)
        value_147 = local_t2p_l380_2a14d53fa9_141
        value_148 = value_147
        value_149 = value_148
        value_150 = local_t2p_l352_a99d0414e6_1
        local_t2p_l381_1f63369ed3_150 = value_150
        value_152 = "debug"
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
        local_t2p_l382_eec980ca0d_153 = value_153
        value_155 = local_t2p_l352_a99d0414e6_1
        local_t2p_l383_c3ad26a57c_155 = value_155
        value_157 = local_t2p_l383_c3ad26a57c_155
        value_158 = "_method"
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
        value_160 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_157, value_159, True)
        local_t2p_l384_0b8bfe78f7_160 = value_160
        value_162 = local_t2p_l383_c3ad26a57c_155
        value_163 = local_t2p_l384_0b8bfe78f7_160
        value_164 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_162, value_163, True)
        local_t2p_l385_56d5c46ce1_164 = value_164
        value_166 = local_t2p_l385_56d5c46ce1_164
        value_167 = local_t2p_l383_c3ad26a57c_155
        value_168 = local_t2p_l384_0b8bfe78f7_160
        value_169 = "debug"
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
        value_171 = _Cell(value_170)
        value_172 = 3.0
        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_172,))
        value_174 = _Cell(value_173)
        value_175 = _Vector([value_171, value_174], 2)
        local_t2p_l386_24bcf44e94_175 = _Cell(value_175)
        value_177 = local_t2p_l386_24bcf44e94_175
        value_178 = value_177
        value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_166, value_167, value_168, value_178, True)
        value_180 = value_179
        local_t2p_l387_4172b1a838_180 = value_180
        value_182 = local_t2p_l381_1f63369ed3_150
        value_183 = local_t2p_l382_eec980ca0d_153
        value_184 = local_t2p_l387_4172b1a838_180
        value_185 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_182, value_183, value_184, True, True)
        value_186 = local_t2p_l387_4172b1a838_180
        value_187 = value_186
        value_188 = value_187
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_189
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994"
    if not _by_value:
        local_t2p_l461_2459c399db_0 = local_t2p_l461_2459c399db_0._value if not local_t2p_l461_2459c399db_0._state else local_t2p_l461_2459c399db_0.get()
        local_t2p_l462_8dbc4a143e_1 = local_t2p_l462_8dbc4a143e_1._value if not local_t2p_l462_8dbc4a143e_1._state else local_t2p_l462_8dbc4a143e_1.get()
        local_t2p_l463_04970c883d_2 = local_t2p_l463_04970c883d_2._value if not local_t2p_l463_04970c883d_2._state else local_t2p_l463_04970c883d_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994, unit_51fda80c043a, unit_c54183645c97
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994 = True
    try:
        value_4 = local_t2p_l461_2459c399db_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l462_8dbc4a143e_1
        value_7 = local_t2p_l463_04970c883d_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = _Cell(value_8)
        value_10 = unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_method_7_2705e48dc5(state, value_5, value_6, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value
