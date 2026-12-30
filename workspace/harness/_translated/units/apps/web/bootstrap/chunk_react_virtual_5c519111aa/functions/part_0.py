# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e = False
def fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
        local_t2p_l76_7abea40ec6_2 = local_t2p_l76_7abea40ec6_2._value if not local_t2p_l76_7abea40ec6_2._state else local_t2p_l76_7abea40ec6_2.get()
        local_t2p_l78_74f2c69a00_4 = local_t2p_l78_74f2c69a00_4._value if not local_t2p_l78_74f2c69a00_4._state else local_t2p_l78_74f2c69a00_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e, unit_51fda80c043a, unit_aeda36f2ade4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1121____623b19fc6e = True
    try:
        value_6 = local_t2p_l74_dfd2936577_0
        value_7 = local_t2p_l78_74f2c69a00_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l75_8904cfc5f1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l76_7abea40ec6_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l78_74f2c69a00_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l78_74f2c69a00_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_fn_1121____f549f87007(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b = False
def fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b(state, local_t2p_l594_2eb9e74e20_0, local_t2p_l595_702cd2a90c_1, local_t2p_l596_a29b823e1a_2):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35752____c7f547f71b = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "document", True, True)
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = "undefined"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "scrollY", True)
            value_14 = value_16
        else:
            value_17 = 0.0
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
            value_14 = value_18
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3 = False
def fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3(state, local_t2p_l1149_9821e3a5c3_0, local_t2p_l1150_5c304d2740_1, local_t2p_l1151_df4acaaa09_2, local_t2p_l1152_98e9b8f484_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3"
    if not _by_value:
        local_t2p_l1149_9821e3a5c3_0 = local_t2p_l1149_9821e3a5c3_0._value if not local_t2p_l1149_9821e3a5c3_0._state else local_t2p_l1149_9821e3a5c3_0.get()
        local_t2p_l1150_5c304d2740_1 = local_t2p_l1150_5c304d2740_1._value if not local_t2p_l1150_5c304d2740_1._state else local_t2p_l1150_5c304d2740_1.get()
        local_t2p_l1152_98e9b8f484_3 = local_t2p_l1152_98e9b8f484_3._value if not local_t2p_l1152_98e9b8f484_3._state else local_t2p_l1152_98e9b8f484_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3, unit_51fda80c043a, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3 = True
    try:
        value_5 = local_t2p_l1152_98e9b8f484_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1149_9821e3a5c3_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1150_5c304d2740_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1152_98e9b8f484_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1152_98e9b8f484_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1152_98e9b8f484_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_5017____eeaa52cef6(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48 = False
def fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48(state, local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2, local_t2p_l1239_e2d518f83b_3, local_t2p_l1240_56958605a0_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48"
    if not _by_value:
        local_t2p_l1237_51684aa8a9_1 = local_t2p_l1237_51684aa8a9_1._value if not local_t2p_l1237_51684aa8a9_1._state else local_t2p_l1237_51684aa8a9_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_28816____ecccd5eb48 = True
    try:
        value_6 = local_t2p_l1237_51684aa8a9_1
        local_t2p_l1241_07ee27cf61_6 = value_6
        value_8 = "rafId"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        local_t2p_l1242_d079ed5c2a_9 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l1243_5b54c06045_11 = value_11
        value_13 = local_t2p_l1241_07ee27cf61_6
        value_14 = local_t2p_l1242_d079ed5c2a_9
        value_15 = local_t2p_l1243_5b54c06045_11
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_13, value_14, value_15, True, True)
        value_17 = local_t2p_l1243_5b54c06045_11
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l1237_51684aa8a9_1
        local_t2p_l1244_e0127f2446_20 = value_20
        value_22 = local_t2p_l1244_e0127f2446_20
        value_23 = "reconcileScroll"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l1245_da2743213b_25 = value_25
        value_27 = local_t2p_l1244_e0127f2446_20
        value_28 = local_t2p_l1245_da2743213b_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l1246_5287da8115_29 = value_29
        value_31 = local_t2p_l1246_5287da8115_29
        value_32 = local_t2p_l1244_e0127f2446_20
        value_33 = local_t2p_l1245_da2743213b_25
        value_34 = _Vector([], 0)
        local_t2p_l1247_0bd84eebd7_34 = _Cell(value_34)
        value_36 = local_t2p_l1247_0bd84eebd7_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_37, True)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_40
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a = False
def fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a(state, local_t2p_l1793_b2f3ee854f_0, local_t2p_l1794_f965f68674_1, local_t2p_l1795_d9fa071600_2, local_t2p_l1796_098da13589_3, local_t2p_l1797_583abe6cce_4, local_t2p_l1798_f92d3c0738_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a"
    if not _by_value:
        local_t2p_l1794_f965f68674_1 = local_t2p_l1794_f965f68674_1._value if not local_t2p_l1794_f965f68674_1._state else local_t2p_l1794_f965f68674_1.get()
        local_t2p_l1798_f92d3c0738_5 = local_t2p_l1798_f92d3c0738_5._value if not local_t2p_l1798_f92d3c0738_5._state else local_t2p_l1798_f92d3c0738_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a = True
    try:
        value_7 = local_t2p_l1794_f965f68674_1
        local_t2p_l1799_9a9d270da1_7 = value_7
        value_9 = local_t2p_l1799_9a9d270da1_7
        value_10 = "notify"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l1800_9f6d11f8b0_12 = value_12
        value_14 = local_t2p_l1799_9a9d270da1_7
        value_15 = local_t2p_l1800_9f6d11f8b0_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l1801_9eb8df6596_16 = value_16
        value_18 = local_t2p_l1801_9eb8df6596_16
        value_19 = local_t2p_l1799_9a9d270da1_7
        value_20 = local_t2p_l1800_9f6d11f8b0_12
        value_21 = local_t2p_l1798_f92d3c0738_5
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l1802_17c11b5b6a_23 = _Cell(value_23)
        value_25 = local_t2p_l1802_17c11b5b6a_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e = False
def fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e(state, local_t2p_l1820_ade621eb4f_0, local_t2p_l1821_0790a6e4dc_1, local_t2p_l1822_f71eb15f2a_2, local_t2p_l1823_5641d3b67c_3, local_t2p_l1824_952d32cf88_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e"
    if not _by_value:
        local_t2p_l1824_952d32cf88_4 = local_t2p_l1824_952d32cf88_4._value if not local_t2p_l1824_952d32cf88_4._state else local_t2p_l1824_952d32cf88_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e = True
    try:
        value_6 = local_t2p_l1824_952d32cf88_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = _Vector([], 0)
        local_t2p_l1825_e924b29b3d_8 = _Cell(value_8)
        value_10 = local_t2p_l1825_e924b29b3d_8
        value_11 = value_10
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_11, "d", True, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea = False
def fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea(state, local_t2p_l1890_ed09ee3299_0, local_t2p_l1891_a5f4bf42ff_1, local_t2p_l1892_7e834fefd5_2, local_t2p_l1893_8b144a1ce0_3, local_t2p_l1894_2c10ac8920_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea"
    if not _by_value:
        local_t2p_l1891_a5f4bf42ff_1 = local_t2p_l1891_a5f4bf42ff_1._value if not local_t2p_l1891_a5f4bf42ff_1._state else local_t2p_l1891_a5f4bf42ff_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_11216____495b3dbbea = True
    try:
        value_6 = local_t2p_l1891_a5f4bf42ff_1
        local_t2p_l1895_7046e2934f_6 = value_6
        value_8 = local_t2p_l1895_7046e2934f_6
        value_9 = "cleanup"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l1896_d8e19aa529_11 = value_11
        value_13 = local_t2p_l1895_7046e2934f_6
        value_14 = local_t2p_l1896_d8e19aa529_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1897_b3d2fb176d_15 = value_15
        value_17 = local_t2p_l1897_b3d2fb176d_15
        value_18 = local_t2p_l1895_7046e2934f_6
        value_19 = local_t2p_l1896_d8e19aa529_11
        value_20 = _Vector([], 0)
        local_t2p_l1898_567562dcd4_20 = _Cell(value_20)
        value_22 = local_t2p_l1898_567562dcd4_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a = False
def fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a(state, local_t2p_l1910_b534dde5ce_0, local_t2p_l1911_b649cd1f4c_1, local_t2p_l1912_3acad03da0_2, local_t2p_l1913_c6d270a1f2_3, local_t2p_l1914_35bf4bfbae_4, local_t2p_l1915_3f4f0d543f_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a"
    if not _by_value:
        local_t2p_l1910_b534dde5ce_0 = local_t2p_l1910_b534dde5ce_0._value if not local_t2p_l1910_b534dde5ce_0._state else local_t2p_l1910_b534dde5ce_0.get()
        local_t2p_l1911_b649cd1f4c_1 = local_t2p_l1911_b649cd1f4c_1._value if not local_t2p_l1911_b649cd1f4c_1._state else local_t2p_l1911_b649cd1f4c_1.get()
        local_t2p_l1912_3acad03da0_2 = local_t2p_l1912_3acad03da0_2._value if not local_t2p_l1912_3acad03da0_2._state else local_t2p_l1912_3acad03da0_2.get()
        local_t2p_l1913_c6d270a1f2_3 = local_t2p_l1913_c6d270a1f2_3._value if not local_t2p_l1913_c6d270a1f2_3._state else local_t2p_l1913_c6d270a1f2_3.get()
        local_t2p_l1915_3f4f0d543f_5 = local_t2p_l1915_3f4f0d543f_5._value if not local_t2p_l1915_3f4f0d543f_5._state else local_t2p_l1915_3f4f0d543f_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a = True
    try:
        value_7 = local_t2p_l1910_b534dde5ce_0
        value_8 = local_t2p_l1911_b649cd1f4c_1
        value_9 = local_t2p_l1915_3f4f0d543f_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1912_3acad03da0_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1913_c6d270a1f2_3
        value_14 = _Cell(value_13)
        value_15 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_11205____80c379d011(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236 = False
def fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236(state, local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1, local_t2p_l2051_e7ca4a2013_2, local_t2p_l2052_3fc2f58468_3, local_t2p_l2053_417bc2a860_4, local_t2p_l2054_6957ba8b43_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236"
    if not _by_value:
        local_t2p_l2049_64bdd6372b_0 = local_t2p_l2049_64bdd6372b_0._value if not local_t2p_l2049_64bdd6372b_0._state else local_t2p_l2049_64bdd6372b_0.get()
        local_t2p_l2050_4153e5699b_1 = local_t2p_l2050_4153e5699b_1._value if not local_t2p_l2050_4153e5699b_1._state else local_t2p_l2050_4153e5699b_1.get()
        local_t2p_l2051_e7ca4a2013_2 = local_t2p_l2051_e7ca4a2013_2._value if not local_t2p_l2051_e7ca4a2013_2._state else local_t2p_l2051_e7ca4a2013_2.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236, unit_4029e073410b, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236 = True
    try:
        value_7 = local_t2p_l2050_4153e5699b_1
        local_t2p_l2055_903339b70d_7 = value_7
        value_9 = "_iosTouching"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        local_t2p_l2056_5152425bb9_10 = value_10
        value_12 = False
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l2057_144e9cf091_13 = value_13
        value_15 = local_t2p_l2055_903339b70d_7
        value_16 = local_t2p_l2056_5152425bb9_10
        value_17 = local_t2p_l2057_144e9cf091_13
        value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_15, value_16, value_17, True, True)
        value_19 = local_t2p_l2057_144e9cf091_13
        value_20 = value_19
        value_21 = value_20
        value_22 = local_t2p_l2051_e7ca4a2013_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = _Vector([], 0)
        local_t2p_l2058_19d22b17ee_25 = _Cell(value_25)
        value_27 = local_t2p_l2058_19d22b17ee_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_28, "isIOSWebKit", True, True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        value_31 = not (value_30)
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        local_t2p_l2059_8a28fed5bd_33 = value_33
        value_35 = local_t2p_l2059_8a28fed5bd_33
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_38 = local_t2p_l2059_8a28fed5bd_33
            value_37 = value_38
        else:
            value_39 = local_t2p_l2050_4153e5699b_1
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "targetWindow", True)
            value_41 = _Cell(value_40)
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_43 = _Cell(value_42)
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_41, value_43)
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            value_37 = value_46
        value_47 = value_37
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_49
        else:
            pass
        value_50 = local_t2p_l2050_4153e5699b_1
        local_t2p_l2060_27627d0809_50 = value_50
        value_52 = "_iosJustTouchEnded"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        local_t2p_l2061_8bd6a5e5f5_53 = value_53
        value_55 = True
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
        local_t2p_l2062_97c7cb64ef_56 = value_56
        value_58 = local_t2p_l2060_27627d0809_50
        value_59 = local_t2p_l2061_8bd6a5e5f5_53
        value_60 = local_t2p_l2062_97c7cb64ef_56
        value_61 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_58, value_59, value_60, True, True)
        value_62 = local_t2p_l2062_97c7cb64ef_56
        value_63 = value_62
        value_64 = value_63
        value_65 = local_t2p_l2050_4153e5699b_1
        local_t2p_l2063_eb7db15486_65 = value_65
        value_67 = "_iosTouchEndTimerId"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        local_t2p_l2064_4787004fb5_68 = value_68
        value_70 = local_t2p_l2050_4153e5699b_1
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "targetWindow", True)
        local_t2p_l2065_f818bd569b_71 = value_71
        value_73 = local_t2p_l2065_f818bd569b_71
        value_74 = "setTimeout"
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_75, True)
        local_t2p_l2066_d5a66c5a64_76 = value_76
        value_78 = local_t2p_l2065_f818bd569b_71
        value_79 = local_t2p_l2066_d5a66c5a64_76
        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_78, value_79, True)
        local_t2p_l2067_d8eca857ac_80 = value_80
        value_82 = local_t2p_l2067_d8eca857ac_80
        value_83 = local_t2p_l2065_f818bd569b_71
        value_84 = local_t2p_l2066_d5a66c5a64_76
        value_85 = local_t2p_l2049_64bdd6372b_0
        value_86 = _Cell(value_85)
        value_87 = local_t2p_l2050_4153e5699b_1
        value_88 = _Cell(value_87)
        def value_89(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_90 = capture0._value if not capture0._state else capture0.get()
                value_91 = _Cell(value_90)
                value_92 = capture1._value if not capture1._state else capture1.get()
                value_93 = _storage._copy_e18b50ad06c684(value_92, True)
                value_94 = _Cell(value_93)
                return value_89(value_91, value_94)
            return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c), (state, capture0, capture1,))
        value_95 = value_89(value_86, value_88)
        value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._flushIosDeferredIfReady()}", False, True, value_95, True)
        value_97 = _Cell(value_96)
        value_98 = 150.0
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_98,))
        value_100 = _Cell(value_99)
        value_101 = _Vector([value_97, value_100], 2)
        local_t2p_l2068_5377bab668_101 = _Cell(value_101)
        value_103 = local_t2p_l2068_5377bab668_101
        value_104 = value_103
        value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_82, value_83, value_84, value_104, True)
        value_106 = value_105
        local_t2p_l2069_8a3b829e20_106 = value_106
        value_108 = local_t2p_l2063_eb7db15486_65
        value_109 = local_t2p_l2064_4787004fb5_68
        value_110 = local_t2p_l2069_8a3b829e20_106
        value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_108, value_109, value_110, True, True)
        value_112 = local_t2p_l2069_8a3b829e20_106
        value_113 = value_112
        value_114 = value_113
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_115
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a = False
def fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a(state, local_t2p_l2243_4c84cda429_0, local_t2p_l2244_fba5a58686_1, local_t2p_l2245_ae922251fc_2, local_t2p_l2246_14a87b5388_3, local_t2p_l2247_5465214602_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a"
    if not _by_value:
        local_t2p_l2244_fba5a58686_1 = local_t2p_l2244_fba5a58686_1._value if not local_t2p_l2244_fba5a58686_1._state else local_t2p_l2244_fba5a58686_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cur", False, True)
        local_t2p_l2248_74cce6a289_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "max", False, True)
        local_t2p_l2249_a7ee77522f_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "delta", False, True)
        local_t2p_l2250_bc78649bad_10 = value_10
        value_12 = local_t2p_l2244_fba5a58686_1
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "_iosDeferredAdjustment", True)
        value_14 = 0.0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_20
        else:
            pass
        value_21 = local_t2p_l2244_fba5a58686_1
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "isScrolling", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_24
        else:
            pass
        value_25 = local_t2p_l2244_fba5a58686_1
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "_iosTouching", True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_28
        else:
            pass
        value_29 = local_t2p_l2244_fba5a58686_1
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "_iosJustTouchEnded", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l2248_74cce6a289_6
        value_34 = local_t2p_l2244_fba5a58686_1
        local_t2p_l2251_949fac3eb5_34 = value_34
        value_36 = local_t2p_l2251_949fac3eb5_34
        value_37 = "getScrollOffset"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l2252_a76c7c5586_39 = value_39
        value_41 = local_t2p_l2251_949fac3eb5_34
        value_42 = local_t2p_l2252_a76c7c5586_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l2253_3096a5c0b8_43 = value_43
        value_45 = local_t2p_l2253_3096a5c0b8_43
        value_46 = local_t2p_l2251_949fac3eb5_34
        value_47 = local_t2p_l2252_a76c7c5586_39
        value_48 = _Vector([], 0)
        local_t2p_l2254_daef655804_48 = _Cell(value_48)
        value_50 = local_t2p_l2254_daef655804_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_51, True)
        value_53 = value_52
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_53, True)
        value_55 = local_t2p_l2249_a7ee77522f_8
        value_56 = local_t2p_l2244_fba5a58686_1
        local_t2p_l2255_f5ea7e0899_56 = value_56
        value_58 = local_t2p_l2255_f5ea7e0899_56
        value_59 = "getMaxScrollOffset"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l2256_ff1c995bc5_61 = value_61
        value_63 = local_t2p_l2255_f5ea7e0899_56
        value_64 = local_t2p_l2256_ff1c995bc5_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l2257_6d9a03741a_65 = value_65
        value_67 = local_t2p_l2257_6d9a03741a_65
        value_68 = local_t2p_l2255_f5ea7e0899_56
        value_69 = local_t2p_l2256_ff1c995bc5_61
        value_70 = _Vector([], 0)
        local_t2p_l2258_4d645b49bd_70 = _Cell(value_70)
        value_72 = local_t2p_l2258_4d645b49bd_70
        value_73 = value_72
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_73, True)
        value_75 = value_74
        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_75, True)
        value_77 = local_t2p_l2248_74cce6a289_6
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        value_79 = 0.0
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_79,))
        value_81 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_78, value_80, "Lt", True)
        value_82 = value_81
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
        local_t2p_l2259_01420724b8_83 = value_83
        value_85 = local_t2p_l2259_01420724b8_83
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
        if value_86:
            value_88 = local_t2p_l2259_01420724b8_83
            value_87 = value_88
        else:
            value_89 = local_t2p_l2248_74cce6a289_6
            value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
            value_91 = local_t2p_l2249_a7ee77522f_8
            value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
            value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_90, value_92, "Gt", True)
            value_94 = value_93
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
            value_87 = value_95
        value_96 = value_87
        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_96, True)
        if value_97:
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_98
        else:
            pass
        value_99 = local_t2p_l2244_fba5a58686_1
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "_iosDeferredAdjustment", True)
        value_101 = 0.0
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_101,))
        value_103 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_100, value_102, "Lt", True)
        value_104 = value_103
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_104,))
        local_t2p_l2260_0b6b92a911_105 = value_105
        value_107 = local_t2p_l2260_0b6b92a911_105
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
        if value_108:
            value_110 = local_t2p_l2248_74cce6a289_6
            value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110, True)
            value_112 = local_t2p_l2249_a7ee77522f_8
            value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
            value_114 = 1.0
            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_114,))
            value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_113, value_115, True)
            value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_111, value_116, "Ge", True)
            value_118 = value_117
            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
            value_109 = value_119
        else:
            value_120 = local_t2p_l2260_0b6b92a911_105
            value_109 = value_120
        value_121 = value_109
        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121, True)
        if value_122:
            value_123 = local_t2p_l2244_fba5a58686_1
            local_t2p_l2261_060daab1a6_123 = value_123
            value_125 = "_iosDeferredAdjustment"
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
            local_t2p_l2262_1bffba8a5f_126 = value_126
            value_128 = 0.0
            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_128,))
            local_t2p_l2263_2b24e2487d_129 = value_129
            value_131 = local_t2p_l2261_060daab1a6_123
            value_132 = local_t2p_l2262_1bffba8a5f_126
            value_133 = local_t2p_l2263_2b24e2487d_129
            value_134 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_131, value_132, value_133, True, True)
            value_135 = local_t2p_l2263_2b24e2487d_129
            value_136 = value_135
            value_137 = value_136
            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_138
        else:
            pass
        value_139 = local_t2p_l2250_bc78649bad_10
        value_140 = local_t2p_l2244_fba5a58686_1
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, "_iosDeferredAdjustment", True)
        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_139, value_141, True)
        value_143 = local_t2p_l2244_fba5a58686_1
        local_t2p_l2264_adfcef743e_143 = value_143
        value_145 = "_iosDeferredAdjustment"
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
        local_t2p_l2265_6a80d3f0f1_146 = value_146
        value_148 = 0.0
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_148,))
        local_t2p_l2266_ea174b0837_149 = value_149
        value_151 = local_t2p_l2264_adfcef743e_143
        value_152 = local_t2p_l2265_6a80d3f0f1_146
        value_153 = local_t2p_l2266_ea174b0837_149
        value_154 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_151, value_152, value_153, True, True)
        value_155 = local_t2p_l2266_ea174b0837_149
        value_156 = value_155
        value_157 = value_156
        value_158 = local_t2p_l2244_fba5a58686_1
        local_t2p_l2267_4ea27f0f15_158 = value_158
        value_160 = local_t2p_l2267_4ea27f0f15_158
        value_161 = "_scrollToOffset"
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_160, value_162, True)
        local_t2p_l2268_b089d2ef09_163 = value_163
        value_165 = local_t2p_l2267_4ea27f0f15_158
        value_166 = local_t2p_l2268_b089d2ef09_163
        value_167 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_165, value_166, True)
        local_t2p_l2269_a01c996eda_167 = value_167
        value_169 = local_t2p_l2269_a01c996eda_167
        value_170 = local_t2p_l2267_4ea27f0f15_158
        value_171 = local_t2p_l2268_b089d2ef09_163
        value_172 = local_t2p_l2248_74cce6a289_6
        value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172, True)
        value_174 = _Cell(value_173)
        value_175 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2270_5d98dda04f_175 = value_175
        value_177 = local_t2p_l2270_5d98dda04f_175
        value_178 = local_t2p_l2244_fba5a58686_1
        local_t2p_l2271_6e7c434a92_178 = value_178
        value_180 = "scrollAdjustments"
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        local_t2p_l2272_3a3034b26b_181 = value_181
        value_183 = local_t2p_l2271_6e7c434a92_178
        value_184 = local_t2p_l2272_3a3034b26b_181
        value_185 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_183, value_184, True)
        local_t2p_l2273_27c24d3fb4_185 = value_185
        value_187 = local_t2p_l2273_27c24d3fb4_185
        value_188 = local_t2p_l2250_bc78649bad_10
        value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
        value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_187, value_189, True)
        local_t2p_l2274_fd9289a24d_190 = value_190
        value_192 = local_t2p_l2271_6e7c434a92_178
        value_193 = local_t2p_l2272_3a3034b26b_181
        value_194 = local_t2p_l2274_fd9289a24d_190
        value_195 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_192, value_193, value_194, True, True)
        value_196 = local_t2p_l2274_fd9289a24d_190
        value_197 = value_196
        value_198 = value_197
        value_199 = value_198
        value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_177, "adjustments", value_199, True)
        value_201 = local_t2p_l2270_5d98dda04f_175
        value_202 = 0.0
        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_202,))
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_205 = value_204
        value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_201, "behavior", value_205, True)
        value_207 = local_t2p_l2270_5d98dda04f_175
        value_208 = value_207
        value_209 = _Cell(value_208)
        value_210 = _Vector([value_174, value_209], 2)
        local_t2p_l2275_b868aa19b7_210 = _Cell(value_210)
        value_212 = local_t2p_l2275_b868aa19b7_210
        value_213 = value_212
        value_214 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_169, value_170, value_171, value_213, True)
        value_215 = value_214
        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_216
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803 = False
def fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803(state, local_t2p_l2682_caff49f910_0, local_t2p_l2683_2c4d508d0a_1, local_t2p_l2684_a256f8fb03_2, local_t2p_l2685_0a225134e0_3, local_t2p_l2686_8b4b91ee4f_4, local_t2p_l2687_833913b5b0_5, local_t2p_l2688_9dd6769180_6, local_t2p_l2689_4888c41ba6_7, local_t2p_l2690_7126d51fa9_8, local_t2p_l2691_ee8c6adba1_9, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803"
    if not _by_value:
        local_t2p_l2683_2c4d508d0a_1 = local_t2p_l2683_2c4d508d0a_1._value if not local_t2p_l2683_2c4d508d0a_1._state else local_t2p_l2683_2c4d508d0a_1.get()
        local_t2p_l2684_a256f8fb03_2 = local_t2p_l2684_a256f8fb03_2._value if not local_t2p_l2684_a256f8fb03_2._state else local_t2p_l2684_a256f8fb03_2.get()
        local_t2p_l2688_9dd6769180_6 = local_t2p_l2688_9dd6769180_6._value if not local_t2p_l2688_9dd6769180_6._state else local_t2p_l2688_9dd6769180_6.get()
        local_t2p_l2689_4888c41ba6_7 = local_t2p_l2689_4888c41ba6_7._value if not local_t2p_l2689_4888c41ba6_7._state else local_t2p_l2689_4888c41ba6_7.get()
        local_t2p_l2690_7126d51fa9_8 = local_t2p_l2690_7126d51fa9_8._value if not local_t2p_l2690_7126d51fa9_8._state else local_t2p_l2690_7126d51fa9_8.get()
        local_t2p_l2691_ee8c6adba1_9 = local_t2p_l2691_ee8c6adba1_9._value if not local_t2p_l2691_ee8c6adba1_9._state else local_t2p_l2691_ee8c6adba1_9.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803 = True
    try:
        value_11 = local_t2p_l2688_9dd6769180_6
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "length", True)
        value_13 = 0.0
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        local_t2p_l2692_e1e290e3f5_17 = value_17
        value_19 = local_t2p_l2692_e1e290e3f5_17
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_22 = local_t2p_l2692_e1e290e3f5_17
            value_21 = value_22
        else:
            value_23 = local_t2p_l2689_4888c41ba6_7
            value_24 = 0.0
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_25, True)
            value_27 = value_26
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
            value_21 = value_28
        value_29 = value_21
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_31 = local_t2p_l2683_2c4d508d0a_1
            local_t2p_l2693_d067ca8720_31 = value_31
            value_33 = "range"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            local_t2p_l2694_94d6806fe5_34 = value_34
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l2695_12184df097_36 = value_36
            value_38 = local_t2p_l2693_d067ca8720_31
            value_39 = local_t2p_l2694_94d6806fe5_34
            value_40 = local_t2p_l2695_12184df097_36
            value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_38, value_39, value_40, True, True)
            value_42 = local_t2p_l2695_12184df097_36
            value_43 = value_42
            value_44 = value_43
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_45
        else:
            pass
        value_46 = local_t2p_l2683_2c4d508d0a_1
        local_t2p_l2696_da3bdc5dc8_46 = value_46
        value_48 = "range"
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        local_t2p_l2697_70b55e7beb_49 = value_49
        value_51 = local_t2p_l2684_a256f8fb03_2
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = local_t2p_l2688_9dd6769180_6
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l2689_4888c41ba6_7
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l2690_7126d51fa9_8
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l2691_ee8c6adba1_9
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l2691_ee8c6adba1_9
        value_63 = 1.0
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
        value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_62, value_64, True)
        value_66 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
        local_t2p_l2698_3ee82b5c41_67 = value_67
        value_69 = local_t2p_l2698_3ee82b5c41_67
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
        if value_70:
            value_72 = local_t2p_l2683_2c4d508d0a_1
            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "_flatMeasurements", True)
            value_74 = _Cell(value_73)
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_76 = _Cell(value_75)
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_74, value_76)
            value_78 = not (value_77)
            value_79 = value_78
            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
            value_71 = value_80
        else:
            value_81 = local_t2p_l2698_3ee82b5c41_67
            value_71 = value_81
        value_82 = value_71
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
        if value_83:
            value_85 = local_t2p_l2683_2c4d508d0a_1
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "_flatMeasurements", True)
            value_84 = value_86
        else:
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_84 = value_87
        value_88 = _Cell(value_84)
        value_89 = _Vector([value_55, value_57, value_59, value_61, value_88], 5)
        local_t2p_l2699_dcd247604c_89 = _Cell(value_89)
        value_91 = local_t2p_l2699_dcd247604c_89
        value_92 = value_91
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_92, "calculateRangeImpl", True, True)
        local_t2p_l2700_963f2ce52c_93 = value_93
        value_95 = local_t2p_l2696_da3bdc5dc8_46
        value_96 = local_t2p_l2697_70b55e7beb_49
        value_97 = local_t2p_l2700_963f2ce52c_93
        value_98 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_95, value_96, value_97, True, True)
        value_99 = local_t2p_l2700_963f2ce52c_93
        value_100 = value_99
        value_101 = value_100
        value_102 = local_t2p_l2683_2c4d508d0a_1
        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "range", True)
        return value_103
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_104
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3(state, local_t2p_l2921_da523468e0_0, local_t2p_l2922_03dfb49f2b_1, local_t2p_l2923_ad271c2979_2, local_t2p_l2924_edf74d251e_3, local_t2p_l2925_dc1e7ef6a5_4, local_t2p_l2926_6ab9830b34_5, local_t2p_l2927_e8a0277a4c_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3"
    if not _by_value:
        local_t2p_l2922_03dfb49f2b_1 = local_t2p_l2922_03dfb49f2b_1._value if not local_t2p_l2922_03dfb49f2b_1._state else local_t2p_l2922_03dfb49f2b_1.get()
        local_t2p_l2926_6ab9830b34_5 = local_t2p_l2926_6ab9830b34_5._value if not local_t2p_l2926_6ab9830b34_5._state else local_t2p_l2926_6ab9830b34_5.get()
        local_t2p_l2927_e8a0277a4c_6 = local_t2p_l2927_e8a0277a4c_6._value if not local_t2p_l2927_e8a0277a4c_6._state else local_t2p_l2927_e8a0277a4c_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_21369____e4e3c54fd3 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l2928_99ec78c52f_8 = value_8
        value_10 = local_t2p_l2928_99ec78c52f_8
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_11, True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_b", True, True)
        local_t2p_l2929_f30514be7d_13 = value_13
        value_15 = local_t2p_l2929_f30514be7d_13
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_16, True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cachedSize", True, True)
        local_t2p_l2930_23167ebdff_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "itemStart", True, True)
        local_t2p_l2931_cfb537b207_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", True, True)
        local_t2p_l2932_cf62b6983c_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "flat", False, True)
        local_t2p_l2933_9b1cc9eca3_24 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "itemSize", False, True)
        local_t2p_l2934_7e0236214c_26 = value_26
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "delta", False, True)
        local_t2p_l2935_618f3a027c_28 = value_28
        value_30 = local_t2p_l2922_03dfb49f2b_1
        local_t2p_l2936_ce54a83376_30 = value_30
        value_32 = local_t2p_l2936_ce54a83376_30
        value_33 = "isIndexInRange"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l2937_830ad60c4b_35 = value_35
        value_37 = local_t2p_l2936_ce54a83376_30
        value_38 = local_t2p_l2937_830ad60c4b_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l2938_2c4543433e_39 = value_39
        value_41 = local_t2p_l2938_2c4543433e_39
        value_42 = local_t2p_l2936_ce54a83376_30
        value_43 = local_t2p_l2937_830ad60c4b_35
        value_44 = local_t2p_l2926_6ab9830b34_5
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l2939_cce6236fbd_46 = _Cell(value_46)
        value_48 = local_t2p_l2939_cce6236fbd_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_49, True)
        value_51 = value_50
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        value_53 = not (value_52)
        value_54 = value_53
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
        if value_56:
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_57
        else:
            pass
        value_58 = local_t2p_l2930_23167ebdff_18
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_59, True)
        value_61 = local_t2p_l2931_cfb537b207_20
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_62, True)
        value_64 = local_t2p_l2932_cf62b6983c_22
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_65, True)
        value_67 = local_t2p_l2933_9b1cc9eca3_24
        value_68 = local_t2p_l2922_03dfb49f2b_1
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "_flatMeasurements", True)
        value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_69, True)
        value_71 = local_t2p_l2922_03dfb49f2b_1
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "options", True)
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "lanes", True)
        value_74 = 1.0
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
        value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_73, value_75, True)
        value_77 = value_76
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
        local_t2p_l2940_0287974719_78 = value_78
        value_80 = local_t2p_l2940_0287974719_78
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_80, True)
        if value_81:
            value_83 = local_t2p_l2933_9b1cc9eca3_24
            value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_84, value_85, True)
            value_87 = not (value_86)
            value_88 = value_87
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
            value_82 = value_89
        else:
            value_90 = local_t2p_l2940_0287974719_78
            value_82 = value_90
        value_91 = value_82
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
        if value_92:
            value_93 = local_t2p_l2922_03dfb49f2b_1
            value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "options", True)
            local_t2p_l2941_324546b1cc_94 = value_94
            value_96 = local_t2p_l2941_324546b1cc_94
            value_97 = "getItemKey"
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
            value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_96, value_98, True)
            local_t2p_l2942_6945542912_99 = value_99
            value_101 = local_t2p_l2941_324546b1cc_94
            value_102 = local_t2p_l2942_6945542912_99
            value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_101, value_102, True)
            local_t2p_l2943_946d118f9d_103 = value_103
            value_105 = local_t2p_l2943_946d118f9d_103
            value_106 = local_t2p_l2941_324546b1cc_94
            value_107 = local_t2p_l2942_6945542912_99
            value_108 = local_t2p_l2926_6ab9830b34_5
            value_109 = _Cell(value_108)
            value_110 = _Vector([value_109], 1)
            local_t2p_l2944_180957de17_110 = _Cell(value_110)
            value_112 = local_t2p_l2944_180957de17_110
            value_113 = value_112
            value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_105, value_106, value_107, value_113, True)
            value_115 = value_114
            local_t2p_l2945_7700bec1cd_115 = value_115
            value_117 = local_t2p_l2932_cf62b6983c_22
            value_118 = local_t2p_l2945_7700bec1cd_115
            value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_117, value_118, True)
            value_120 = local_t2p_l2945_7700bec1cd_115
            value_121 = value_120
            value_122 = value_121
            value_123 = local_t2p_l2933_9b1cc9eca3_24
            value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
            value_125 = local_t2p_l2926_6ab9830b34_5
            value_126 = 2.0
            value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_126,))
            value_128 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_125, value_127, True)
            value_129 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_124, value_128, True)
            local_t2p_l2946_4b03be0aed_129 = value_129
            value_131 = local_t2p_l2931_cfb537b207_20
            value_132 = local_t2p_l2946_4b03be0aed_129
            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_131, value_132, True)
            value_134 = local_t2p_l2946_4b03be0aed_129
            value_135 = value_134
            value_136 = value_135
            value_137 = local_t2p_l2933_9b1cc9eca3_24
            value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137, True)
            value_139 = local_t2p_l2926_6ab9830b34_5
            value_140 = 2.0
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_140,))
            value_142 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_139, value_141, True)
            value_143 = 1.0
            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_143,))
            value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_142, value_144, True)
            value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_138, value_145, True)
            local_t2p_l2947_2304b6e4e7_146 = value_146
            value_148 = local_t2p_l2930_23167ebdff_18
            value_149 = local_t2p_l2947_2304b6e4e7_146
            value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_148, value_149, True)
            value_151 = local_t2p_l2947_2304b6e4e7_146
            value_152 = value_151
            value_153 = value_152
        else:
            value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "item", False, True)
            local_t2p_l2948_3345584bce_154 = value_154
            value_156 = local_t2p_l2948_3345584bce_154
            value_157 = local_t2p_l2922_03dfb49f2b_1
            value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_157, "measurementsCache", True)
            value_159 = local_t2p_l2926_6ab9830b34_5
            value_160 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_158, value_159, True)
            value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_160, True)
            value_162 = local_t2p_l2948_3345584bce_154
            value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162, True)
            value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_163, True)
            value_165 = not (value_164)
            value_166 = value_165
            value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_166,))
            value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_167, True)
            if value_168:
                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_169
            else:
                pass
            value_170 = local_t2p_l2948_3345584bce_154
            value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, "key", True)
            local_t2p_l2949_a4d4249d01_172 = value_172
            value_174 = local_t2p_l2932_cf62b6983c_22
            value_175 = local_t2p_l2949_a4d4249d01_172
            value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_174, value_175, True)
            value_177 = local_t2p_l2949_a4d4249d01_172
            value_178 = value_177
            value_179 = value_178
            value_180 = local_t2p_l2948_3345584bce_154
            value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180, True)
            value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_181, "start", True)
            local_t2p_l2950_36737c0ead_182 = value_182
            value_184 = local_t2p_l2931_cfb537b207_20
            value_185 = local_t2p_l2950_36737c0ead_182
            value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_184, value_185, True)
            value_187 = local_t2p_l2950_36737c0ead_182
            value_188 = value_187
            value_189 = value_188
            value_190 = local_t2p_l2948_3345584bce_154
            value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190, True)
            value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_191, "size", True)
            local_t2p_l2951_7890f05d04_192 = value_192
            value_194 = local_t2p_l2930_23167ebdff_18
            value_195 = local_t2p_l2951_7890f05d04_192
            value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_194, value_195, True)
            value_197 = local_t2p_l2951_7890f05d04_192
            value_198 = value_197
            value_199 = value_198
        value_200 = local_t2p_l2934_7e0236214c_26
        value_201 = local_t2p_l2922_03dfb49f2b_1
        value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_201, "itemSizeCache", True)
        local_t2p_l2952_3311061a24_202 = value_202
        value_204 = local_t2p_l2952_3311061a24_202
        value_205 = "get"
        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
        value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_204, value_206, True)
        local_t2p_l2953_c7bbb82020_207 = value_207
        value_209 = local_t2p_l2952_3311061a24_202
        value_210 = local_t2p_l2953_c7bbb82020_207
        value_211 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_209, value_210, True)
        local_t2p_l2954_cbe89587fa_211 = value_211
        value_213 = local_t2p_l2954_cbe89587fa_211
        value_214 = local_t2p_l2952_3311061a24_202
        value_215 = local_t2p_l2953_c7bbb82020_207
        value_216 = local_t2p_l2932_cf62b6983c_22
        value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216, True)
        value_218 = _Cell(value_217)
        value_219 = _Vector([value_218], 1)
        local_t2p_l2955_f5a85080ff_219 = _Cell(value_219)
        value_221 = local_t2p_l2955_f5a85080ff_219
        value_222 = value_221
        value_223 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_213, value_214, value_215, value_222, True)
        value_224 = value_223
        local_t2p_l2956_fec476a979_224 = value_224
        value_226 = local_t2p_l2956_fec476a979_224
        value_227 = value_226.tag
        value_228 = value_227 == 0
        value_229 = value_228
        if not value_228:
            value_230 = local_t2p_l2956_fec476a979_224
            value_231 = value_230.tag
            value_232 = value_231 == 1
            value_229 = value_232
        if value_229:
            value_234 = local_t2p_l2930_23167ebdff_18
            value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_234, True)
            value_233 = value_235
        else:
            value_236 = local_t2p_l2956_fec476a979_224
            value_233 = value_236
        value_237 = value_233
        value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_200, value_237, True)
        value_239 = local_t2p_l2935_618f3a027c_28
        value_240 = local_t2p_l2927_e8a0277a4c_6
        value_241 = local_t2p_l2934_7e0236214c_26
        value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241, True)
        value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_240, value_242, True)
        value_244 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_239, value_243, True)
        value_245 = local_t2p_l2935_618f3a027c_28
        value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_245, True)
        value_247 = 0.0
        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_247,))
        value_249 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_246, value_248, True)
        value_250 = not (value_249)
        value_251 = value_250
        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_251,))
        value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_252, True)
        if value_253:
            value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "wasAtEnd", False, True)
            local_t2p_l2957_432cc1fd51_254 = value_254
            value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevTotalSize", False, True)
            local_t2p_l2958_1aef39de95_256 = value_256
            value_258 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scrollOffsetWithAdj", False, True)
            local_t2p_l2959_8b3942af24_258 = value_258
            value_260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defaultShouldAdjust", False, True)
            local_t2p_l2960_92b5eae8dd_260 = value_260
            value_262 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "shouldAdjustScroll", False, True)
            local_t2p_l2961_d12fe6e4bb_262 = value_262
            value_264 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "adjustedSync", True, True)
            local_t2p_l2962_c6d30f3e06_264 = value_264
            value_266 = local_t2p_l2957_432cc1fd51_254
            value_267 = local_t2p_l2922_03dfb49f2b_1
            value_268 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_267, "options", True)
            value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_268, "anchorTo", True)
            value_270 = "end"
            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
            value_272 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_269, value_271, True)
            value_273 = value_272
            value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_273,))
            local_t2p_l2963_2048be8036_274 = _Cell(value_274)
            while True:
                value_276 = True
                if not value_276:
                    break
                try:
                    value_277 = local_t2p_l2963_2048be8036_274._value if not local_t2p_l2963_2048be8036_274._state else local_t2p_l2963_2048be8036_274.get()
                    value_278 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_277, True)
                    if value_278:
                        value_279 = local_t2p_l2922_03dfb49f2b_1
                        value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_279, "scrollState", True)
                        local_t2p_l2964_14861fe307_280 = value_280
                        value_282 = local_t2p_l2928_99ec78c52f_8
                        value_283 = local_t2p_l2964_14861fe307_280
                        value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_282, value_283, True)
                        value_285 = local_t2p_l2964_14861fe307_280
                        value_286 = value_285
                        value_287 = value_286
                        value_288 = _Cell(value_287)
                        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_290 = _Cell(value_289)
                        value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_288, value_290)
                        value_292 = value_291
                        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_292,))
                        value_294 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_293, True)
                        if value_294:
                            value_296 = 0.0
                            value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_296,))
                            value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_299 = value_298
                            value_295 = value_299
                        else:
                            value_300 = local_t2p_l2928_99ec78c52f_8
                            value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300, True)
                            value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_301, "behavior", True)
                            value_295 = value_302
                        value_303 = "smooth"
                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                        value_305 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_295, value_304, True)
                        value_306 = not (value_305)
                        value_307 = value_306
                        value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_307,))
                        local_t2p_l2963_2048be8036_274._value = value_308
                        local_t2p_l2963_2048be8036_274._state = 0
                    else:
                        raise _Break()
                    value_309 = local_t2p_l2963_2048be8036_274._value if not local_t2p_l2963_2048be8036_274._state else local_t2p_l2963_2048be8036_274.get()
                    value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_309, True)
                    if value_310:
                        value_311 = local_t2p_l2922_03dfb49f2b_1
                        local_t2p_l2965_732eec0d1f_311 = value_311
                        value_313 = local_t2p_l2965_732eec0d1f_311
                        value_314 = "getVirtualDistanceFromEnd"
                        value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_314,))
                        value_316 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_313, value_315, True)
                        local_t2p_l2966_87a1a1fcc1_316 = value_316
                        value_318 = local_t2p_l2965_732eec0d1f_311
                        value_319 = local_t2p_l2966_87a1a1fcc1_316
                        value_320 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_318, value_319, True)
                        local_t2p_l2967_7e3f89cce7_320 = value_320
                        value_322 = local_t2p_l2967_7e3f89cce7_320
                        value_323 = local_t2p_l2965_732eec0d1f_311
                        value_324 = local_t2p_l2966_87a1a1fcc1_316
                        value_325 = _Vector([], 0)
                        local_t2p_l2968_14d9bf9c0d_325 = _Cell(value_325)
                        value_327 = local_t2p_l2968_14d9bf9c0d_325
                        value_328 = value_327
                        value_329 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_322, value_323, value_324, value_328, True)
                        value_330 = value_329
                        value_331 = local_t2p_l2922_03dfb49f2b_1
                        value_332 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_331, "options", True)
                        value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_332, "scrollEndThreshold", True)
                        value_334 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_330, value_333, "Le", True)
                        value_335 = value_334
                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_335,))
                        local_t2p_l2963_2048be8036_274._value = value_336
                        local_t2p_l2963_2048be8036_274._state = 0
                    else:
                        raise _Break()
                    raise _Break()
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    pass
                except _Continue:
                    continue
                except _Break:
                    break
            value_337 = local_t2p_l2963_2048be8036_274._value if not local_t2p_l2963_2048be8036_274._state else local_t2p_l2963_2048be8036_274.get()
            value_338 = value_337
            value_339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_266, value_338, True)
            value_340 = local_t2p_l2958_1aef39de95_256
            value_341 = local_t2p_l2957_432cc1fd51_254
            value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341, True)
            value_343 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_342, True)
            if value_343:
                value_345 = local_t2p_l2922_03dfb49f2b_1
                local_t2p_l2969_b7268b6272_345 = value_345
                value_347 = local_t2p_l2969_b7268b6272_345
                value_348 = "getTotalSize"
                value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_348,))
                value_350 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_347, value_349, True)
                local_t2p_l2970_da61af7284_350 = value_350
                value_352 = local_t2p_l2969_b7268b6272_345
                value_353 = local_t2p_l2970_da61af7284_350
                value_354 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_352, value_353, True)
                local_t2p_l2971_c8a9e9d2c3_354 = value_354
                value_356 = local_t2p_l2971_c8a9e9d2c3_354
                value_357 = local_t2p_l2969_b7268b6272_345
                value_358 = local_t2p_l2970_da61af7284_350
                value_359 = _Vector([], 0)
                local_t2p_l2972_0f3ca9c1b4_359 = _Cell(value_359)
                value_361 = local_t2p_l2972_0f3ca9c1b4_359
                value_362 = value_361
                value_363 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_356, value_357, value_358, value_362, True)
                value_364 = value_363
                value_344 = value_364
            else:
                value_365 = 0.0
                value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_365,))
                value_344 = value_366
            value_367 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_340, value_344, True)
            value_368 = local_t2p_l2959_8b3942af24_258
            value_369 = local_t2p_l2922_03dfb49f2b_1
            local_t2p_l2973_800e7dcfd4_369 = value_369
            value_371 = local_t2p_l2973_800e7dcfd4_369
            value_372 = "getScrollOffset"
            value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_372,))
            value_374 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_371, value_373, True)
            local_t2p_l2974_b2c5e57c59_374 = value_374
            value_376 = local_t2p_l2973_800e7dcfd4_369
            value_377 = local_t2p_l2974_b2c5e57c59_374
            value_378 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_376, value_377, True)
            local_t2p_l2975_9375acc5e4_378 = value_378
            value_380 = local_t2p_l2975_9375acc5e4_378
            value_381 = local_t2p_l2973_800e7dcfd4_369
            value_382 = local_t2p_l2974_b2c5e57c59_374
            value_383 = _Vector([], 0)
            local_t2p_l2976_bea3835ac1_383 = _Cell(value_383)
            value_385 = local_t2p_l2976_bea3835ac1_383
            value_386 = value_385
            value_387 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_380, value_381, value_382, value_386, True)
            value_388 = value_387
            value_389 = local_t2p_l2922_03dfb49f2b_1
            value_390 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_389, "scrollAdjustments", True)
            value_391 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_388, value_390, True)
            value_392 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_368, value_391, True)
            value_393 = local_t2p_l2960_92b5eae8dd_260
            value_394 = local_t2p_l2922_03dfb49f2b_1
            value_395 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_394, "itemSizeCache", True)
            local_t2p_l2977_4caf908b11_395 = value_395
            value_397 = local_t2p_l2977_4caf908b11_395
            value_398 = "has"
            value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_398,))
            value_400 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_397, value_399, True)
            local_t2p_l2978_0c2ec2ebfe_400 = value_400
            value_402 = local_t2p_l2977_4caf908b11_395
            value_403 = local_t2p_l2978_0c2ec2ebfe_400
            value_404 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_402, value_403, True)
            local_t2p_l2979_e598ed5474_404 = value_404
            value_406 = local_t2p_l2979_e598ed5474_404
            value_407 = local_t2p_l2977_4caf908b11_395
            value_408 = local_t2p_l2978_0c2ec2ebfe_400
            value_409 = local_t2p_l2932_cf62b6983c_22
            value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409, True)
            value_411 = _Cell(value_410)
            value_412 = _Vector([value_411], 1)
            local_t2p_l2980_0caf4e797e_412 = _Cell(value_412)
            value_414 = local_t2p_l2980_0caf4e797e_412
            value_415 = value_414
            value_416 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_406, value_407, value_408, value_415, True)
            value_417 = value_416
            value_418 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_417, True)
            value_419 = not (value_418)
            value_420 = value_419
            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_420,))
            value_422 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_421, True)
            if value_422:
                value_424 = local_t2p_l2931_cfb537b207_20
                value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424, True)
                value_426 = local_t2p_l2959_8b3942af24_258
                value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426, True)
                value_428 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_425, value_427, "Lt", True)
                value_429 = value_428
                value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_429,))
                value_423 = value_430
            else:
                value_431 = local_t2p_l2931_cfb537b207_20
                value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431, True)
                value_433 = local_t2p_l2934_7e0236214c_26
                value_434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_433, True)
                value_435 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_432, value_434, True)
                value_436 = local_t2p_l2959_8b3942af24_258
                value_437 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_436, True)
                value_438 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_435, value_437, "Le", True)
                value_439 = value_438
                value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_439,))
                local_t2p_l2981_b24843ea65_440 = value_440
                value_442 = local_t2p_l2981_b24843ea65_440
                value_443 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_442, True)
                if value_443:
                    value_445 = local_t2p_l2922_03dfb49f2b_1
                    value_446 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_445, "scrollDirection", True)
                    value_447 = "backward"
                    value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_447,))
                    value_449 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_446, value_448, True)
                    value_450 = not (value_449)
                    value_451 = value_450
                    value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_451,))
                    value_444 = value_452
                else:
                    value_453 = local_t2p_l2981_b24843ea65_440
                    value_444 = value_453
                value_454 = value_444
                value_423 = value_454
            value_455 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_393, value_423, True)
            value_456 = local_t2p_l2961_d12fe6e4bb_262
            value_457 = local_t2p_l2922_03dfb49f2b_1
            value_458 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_457, "scrollState", True)
            local_t2p_l2982_bd5ce9c8b0_458 = value_458
            value_460 = local_t2p_l2929_f30514be7d_13
            value_461 = local_t2p_l2982_bd5ce9c8b0_458
            value_462 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_460, value_461, True)
            value_463 = local_t2p_l2982_bd5ce9c8b0_458
            value_464 = value_463
            value_465 = value_464
            value_466 = _Cell(value_465)
            value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_468 = _Cell(value_467)
            value_469 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_466, value_468)
            value_470 = value_469
            value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_470,))
            value_472 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_471, True)
            if value_472:
                value_474 = 0.0
                value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_474,))
                value_476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_477 = value_476
                value_473 = value_477
            else:
                value_478 = local_t2p_l2929_f30514be7d_13
                value_479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_478, True)
                value_480 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_479, "behavior", True)
                value_473 = value_480
            value_481 = "smooth"
            value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_481,))
            value_483 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_473, value_482, True)
            value_484 = not (value_483)
            value_485 = value_484
            value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_485,))
            local_t2p_l2983_3faeab1e86_486 = value_486
            value_488 = local_t2p_l2983_3faeab1e86_486
            value_489 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_488, True)
            if value_489:
                value_491 = local_t2p_l2922_03dfb49f2b_1
                value_492 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_491, "shouldAdjustScrollPositionOnItemSizeChange", True)
                value_493 = 0.0
                value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_493,))
                value_495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_496 = value_495
                value_497 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_492, value_496, True)
                value_498 = not (value_497)
                value_499 = value_498
                value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_499,))
                value_501 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_500, True)
                if value_501:
                    value_503 = local_t2p_l2922_03dfb49f2b_1
                    local_t2p_l2984_cbe4bb373e_503 = value_503
                    value_505 = local_t2p_l2984_cbe4bb373e_503
                    value_506 = "shouldAdjustScrollPositionOnItemSizeChange"
                    value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_506,))
                    value_508 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_505, value_507, True)
                    local_t2p_l2985_684f23c99a_508 = value_508
                    value_510 = local_t2p_l2984_cbe4bb373e_503
                    value_511 = local_t2p_l2985_684f23c99a_508
                    value_512 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_510, value_511, True)
                    local_t2p_l2986_928f54bfa2_512 = value_512
                    value_514 = local_t2p_l2986_928f54bfa2_512
                    value_515 = local_t2p_l2984_cbe4bb373e_503
                    value_516 = local_t2p_l2985_684f23c99a_508
                    value_517 = local_t2p_l2922_03dfb49f2b_1
                    value_518 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_517, "measurementsCache", True)
                    value_519 = local_t2p_l2926_6ab9830b34_5
                    value_520 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_518, value_519, True)
                    local_t2p_l2987_500d4e8520_520 = value_520
                    value_522 = local_t2p_l2987_500d4e8520_520
                    value_523 = value_522.tag
                    value_524 = value_523 == 0
                    value_525 = value_524
                    if not value_524:
                        value_526 = local_t2p_l2987_500d4e8520_520
                        value_527 = value_526.tag
                        value_528 = value_527 == 1
                        value_525 = value_528
                    if value_525:
                        value_530 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l2988_e06f566516_530 = value_530
                        value_532 = local_t2p_l2988_e06f566516_530
                        value_533 = local_t2p_l2926_6ab9830b34_5
                        value_534 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_532, "index", value_533, True)
                        value_535 = local_t2p_l2988_e06f566516_530
                        value_536 = local_t2p_l2932_cf62b6983c_22
                        value_537 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_536, True)
                        value_538 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_535, "key", value_537, True)
                        value_539 = local_t2p_l2988_e06f566516_530
                        value_540 = local_t2p_l2931_cfb537b207_20
                        value_541 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_540, True)
                        value_542 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_539, "start", value_541, True)
                        value_543 = local_t2p_l2988_e06f566516_530
                        value_544 = local_t2p_l2930_23167ebdff_18
                        value_545 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_544, True)
                        value_546 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_543, "size", value_545, True)
                        value_547 = local_t2p_l2988_e06f566516_530
                        value_548 = local_t2p_l2931_cfb537b207_20
                        value_549 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_548, True)
                        value_550 = local_t2p_l2930_23167ebdff_18
                        value_551 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_550, True)
                        value_552 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_549, value_551, True)
                        value_553 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_547, "end", value_552, True)
                        value_554 = local_t2p_l2988_e06f566516_530
                        value_555 = 0.0
                        value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_555,))
                        value_557 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_554, "lane", value_556, True)
                        value_558 = local_t2p_l2988_e06f566516_530
                        value_559 = value_558
                        value_529 = value_559
                    else:
                        value_560 = local_t2p_l2987_500d4e8520_520
                        value_529 = value_560
                    value_561 = value_529
                    value_562 = _Cell(value_561)
                    value_563 = local_t2p_l2935_618f3a027c_28
                    value_564 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_563, True)
                    value_565 = _Cell(value_564)
                    value_566 = local_t2p_l2922_03dfb49f2b_1
                    value_567 = _Cell(value_566)
                    value_568 = _Vector([value_562, value_565, value_567], 3)
                    local_t2p_l2989_ac45644fe9_568 = _Cell(value_568)
                    value_570 = local_t2p_l2989_ac45644fe9_568
                    value_571 = value_570
                    value_572 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_514, value_515, value_516, value_571, True)
                    value_573 = value_572
                    value_502 = value_573
                else:
                    value_574 = local_t2p_l2960_92b5eae8dd_260
                    value_575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_574, True)
                    value_502 = value_575
                value_490 = value_502
            else:
                value_576 = local_t2p_l2983_3faeab1e86_486
                value_490 = value_576
            value_577 = value_490
            value_578 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_456, value_577, True)
            value_579 = local_t2p_l2922_03dfb49f2b_1
            value_580 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_579, "pendingMin", True)
            value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_582 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_580, value_581, True)
            value_583 = value_582
            value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_583,))
            local_t2p_l2990_f665050296_584 = value_584
            value_586 = local_t2p_l2990_f665050296_584
            value_587 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_586, True)
            if value_587:
                value_589 = local_t2p_l2990_f665050296_584
                value_588 = value_589
            else:
                value_590 = local_t2p_l2926_6ab9830b34_5
                value_591 = local_t2p_l2922_03dfb49f2b_1
                value_592 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_591, "pendingMin", True)
                value_593 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_590, value_592, "Lt", True)
                value_594 = value_593
                value_595 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_594,))
                value_588 = value_595
            value_596 = value_588
            value_597 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_596, True)
            if value_597:
                value_598 = local_t2p_l2922_03dfb49f2b_1
                local_t2p_l2991_8388de3926_598 = value_598
                value_600 = "pendingMin"
                value_601 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_600,))
                local_t2p_l2992_3109e5909f_601 = value_601
                value_603 = local_t2p_l2926_6ab9830b34_5
                local_t2p_l2993_e5cea47005_603 = value_603
                value_605 = local_t2p_l2991_8388de3926_598
                value_606 = local_t2p_l2992_3109e5909f_601
                value_607 = local_t2p_l2993_e5cea47005_603
                value_608 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_605, value_606, value_607, True, True)
                value_609 = local_t2p_l2993_e5cea47005_603
                value_610 = value_609
                value_611 = value_610
            else:
                pass
            value_612 = local_t2p_l2922_03dfb49f2b_1
            value_613 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_612, "itemSizeCache", True)
            local_t2p_l2994_cd3209d387_613 = value_613
            value_615 = local_t2p_l2994_cd3209d387_613
            value_616 = "set"
            value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_616,))
            value_618 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_615, value_617, True)
            local_t2p_l2995_862335a8ef_618 = value_618
            value_620 = local_t2p_l2994_cd3209d387_613
            value_621 = local_t2p_l2995_862335a8ef_618
            value_622 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_620, value_621, True)
            local_t2p_l2996_476de69057_622 = value_622
            value_624 = local_t2p_l2996_476de69057_622
            value_625 = local_t2p_l2994_cd3209d387_613
            value_626 = local_t2p_l2995_862335a8ef_618
            value_627 = local_t2p_l2932_cf62b6983c_22
            value_628 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_627, True)
            value_629 = _Cell(value_628)
            value_630 = local_t2p_l2927_e8a0277a4c_6
            value_631 = _Cell(value_630)
            value_632 = _Vector([value_629, value_631], 2)
            local_t2p_l2997_9edd02748a_632 = _Cell(value_632)
            value_634 = local_t2p_l2997_9edd02748a_632
            value_635 = value_634
            value_636 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_624, value_625, value_626, value_635, True)
            value_637 = value_636
            value_638 = local_t2p_l2922_03dfb49f2b_1
            local_t2p_l2998_84fcc5a97f_638 = value_638
            value_640 = "itemSizeCacheVersion"
            value_641 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_640,))
            local_t2p_l2999_1add79faf1_641 = value_641
            value_643 = local_t2p_l2998_84fcc5a97f_638
            value_644 = local_t2p_l2999_1add79faf1_641
            value_645 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_643, value_644, True)
            value_646 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_645, True)
            local_t2p_l3000_0369104f6f_646 = value_646
            value_648 = local_t2p_l3000_0369104f6f_646
            value_649 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_648, 1.0, True)
            local_t2p_l3001_4271ffbde1_649 = value_649
            value_651 = local_t2p_l2998_84fcc5a97f_638
            value_652 = local_t2p_l2999_1add79faf1_641
            value_653 = local_t2p_l3001_4271ffbde1_649
            value_654 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_651, value_652, value_653, True, True)
            value_655 = local_t2p_l3000_0369104f6f_646
            value_656 = value_655
            value_657 = local_t2p_l2962_c6d30f3e06_264
            value_658 = False
            value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_658,))
            value_660 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_657, value_659, True)
            value_661 = local_t2p_l2957_432cc1fd51_254
            value_662 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_661, True)
            value_663 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_662, True)
            if value_663:
                value_664 = local_t2p_l2922_03dfb49f2b_1
                local_t2p_l3002_91894a82a2_664 = value_664
                value_666 = local_t2p_l3002_91894a82a2_664
                value_667 = "applyScrollAdjustment"
                value_668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_667,))
                value_669 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_666, value_668, True)
                local_t2p_l3003_bab5fb34ad_669 = value_669
                value_671 = local_t2p_l3002_91894a82a2_664
                value_672 = local_t2p_l3003_bab5fb34ad_669
                value_673 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_671, value_672, True)
                local_t2p_l3004_fceeff3972_673 = value_673
                value_675 = local_t2p_l3004_fceeff3972_673
                value_676 = local_t2p_l3002_91894a82a2_664
                value_677 = local_t2p_l3003_bab5fb34ad_669
                value_678 = local_t2p_l2922_03dfb49f2b_1
                local_t2p_l3005_9c00d9758b_678 = value_678
                value_680 = local_t2p_l3005_9c00d9758b_678
                value_681 = "getTotalSize"
                value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_681,))
                value_683 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_680, value_682, True)
                local_t2p_l3006_1fb9c51a75_683 = value_683
                value_685 = local_t2p_l3005_9c00d9758b_678
                value_686 = local_t2p_l3006_1fb9c51a75_683
                value_687 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_685, value_686, True)
                local_t2p_l3007_ea8d16d77c_687 = value_687
                value_689 = local_t2p_l3007_ea8d16d77c_687
                value_690 = local_t2p_l3005_9c00d9758b_678
                value_691 = local_t2p_l3006_1fb9c51a75_683
                def value_692():
                    nonlocal local_t2p_l2922_03dfb49f2b_1, local_t2p_l2926_6ab9830b34_5, local_t2p_l2927_e8a0277a4c_6
                    value_693 = _Vector([], 0)
                    local_t2p_l3008_50fe057c14_693 = _Cell(value_693)
                    value_695 = local_t2p_l3008_50fe057c14_693
                    value_696 = value_695
                    return value_696
                value_697 = value_692()
                value_698 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_689, value_690, value_691, value_697, True)
                value_699 = value_698
                value_700 = local_t2p_l2958_1aef39de95_256
                value_701 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_700, True)
                value_702 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_699, value_701, True)
                value_703 = _Cell(value_702)
                value_704 = _Vector([value_703], 1)
                local_t2p_l3009_cb549b8a5f_704 = _Cell(value_704)
                value_706 = local_t2p_l3009_cb549b8a5f_704
                value_707 = value_706
                value_708 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_675, value_676, value_677, value_707, True)
                value_709 = value_708
                local_t2p_l3010_fc6055190d_709 = value_709
                value_711 = local_t2p_l2962_c6d30f3e06_264
                value_712 = local_t2p_l3010_fc6055190d_709
                value_713 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_711, value_712, True)
                value_714 = local_t2p_l3010_fc6055190d_709
                value_715 = value_714
                value_716 = value_715
            else:
                value_717 = local_t2p_l2961_d12fe6e4bb_262
                value_718 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_717, True)
                value_719 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_718, True)
                if value_719:
                    value_720 = local_t2p_l2922_03dfb49f2b_1
                    local_t2p_l3011_99f9ac30b2_720 = value_720
                    value_722 = local_t2p_l3011_99f9ac30b2_720
                    value_723 = "applyScrollAdjustment"
                    value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_723,))
                    value_725 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_722, value_724, True)
                    local_t2p_l3012_3c7a8a014d_725 = value_725
                    value_727 = local_t2p_l3011_99f9ac30b2_720
                    value_728 = local_t2p_l3012_3c7a8a014d_725
                    value_729 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_727, value_728, True)
                    local_t2p_l3013_f9a436be0f_729 = value_729
                    value_731 = local_t2p_l3013_f9a436be0f_729
                    value_732 = local_t2p_l3011_99f9ac30b2_720
                    value_733 = local_t2p_l3012_3c7a8a014d_725
                    value_734 = local_t2p_l2935_618f3a027c_28
                    value_735 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_734, True)
                    value_736 = _Cell(value_735)
                    value_737 = _Vector([value_736], 1)
                    local_t2p_l3014_68ab9c2383_737 = _Cell(value_737)
                    value_739 = local_t2p_l3014_68ab9c2383_737
                    value_740 = value_739
                    value_741 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_731, value_732, value_733, value_740, True)
                    value_742 = value_741
                    local_t2p_l3015_81ef16eec8_742 = value_742
                    value_744 = local_t2p_l2962_c6d30f3e06_264
                    value_745 = local_t2p_l3015_81ef16eec8_742
                    value_746 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_744, value_745, True)
                    value_747 = local_t2p_l3015_81ef16eec8_742
                    value_748 = value_747
                    value_749 = value_748
                else:
                    pass
            value_750 = local_t2p_l2922_03dfb49f2b_1
            local_t2p_l3016_aaf11c3d60_750 = value_750
            value_752 = local_t2p_l3016_aaf11c3d60_750
            value_753 = "notify"
            value_754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_753,))
            value_755 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_752, value_754, True)
            local_t2p_l3017_f952c3169c_755 = value_755
            value_757 = local_t2p_l3016_aaf11c3d60_750
            value_758 = local_t2p_l3017_f952c3169c_755
            value_759 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_757, value_758, True)
            local_t2p_l3018_a7e44a007d_759 = value_759
            value_761 = local_t2p_l3018_a7e44a007d_759
            value_762 = local_t2p_l3016_aaf11c3d60_750
            value_763 = local_t2p_l3017_f952c3169c_755
            value_764 = local_t2p_l2962_c6d30f3e06_264
            value_765 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_764, True)
            value_766 = _Cell(value_765)
            value_767 = _Vector([value_766], 1)
            local_t2p_l3019_6d383f1730_767 = _Cell(value_767)
            value_769 = local_t2p_l3019_6d383f1730_767
            value_770 = value_769
            value_771 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_761, value_762, value_763, value_770, True)
            value_772 = value_771
        else:
            pass
        value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_773
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff = False
def fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff(state, local_t2p_l3144_61af49c519_0, local_t2p_l3145_8fe8ab4370_1, local_t2p_l3146_dd96ffb509_2, local_t2p_l3147_4b245c88ca_3, local_t2p_l3148_6f6045b7e7_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff"
    if not _by_value:
        local_t2p_l3145_8fe8ab4370_1 = local_t2p_l3145_8fe8ab4370_1._value if not local_t2p_l3145_8fe8ab4370_1._state else local_t2p_l3145_8fe8ab4370_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l3149_b822c2e052_6 = value_6
        value_8 = local_t2p_l3149_b822c2e052_6
        value_9 = "max"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l3150_e6c8b2b259_11 = value_11
        value_13 = local_t2p_l3149_b822c2e052_6
        value_14 = local_t2p_l3150_e6c8b2b259_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l3151_dfbaa1d4ad_15 = value_15
        value_17 = local_t2p_l3151_dfbaa1d4ad_15
        value_18 = local_t2p_l3149_b822c2e052_6
        value_19 = local_t2p_l3150_e6c8b2b259_11
        value_20 = local_t2p_l3145_8fe8ab4370_1
        local_t2p_l3152_f7d00e373d_20 = value_20
        value_22 = local_t2p_l3152_f7d00e373d_20
        value_23 = "getTotalSize"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l3153_374439c096_25 = value_25
        value_27 = local_t2p_l3152_f7d00e373d_20
        value_28 = local_t2p_l3153_374439c096_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l3154_7cdae9ef5a_29 = value_29
        value_31 = local_t2p_l3154_7cdae9ef5a_29
        value_32 = local_t2p_l3152_f7d00e373d_20
        value_33 = local_t2p_l3153_374439c096_25
        value_34 = _Vector([], 0)
        local_t2p_l3155_6f830824e2_34 = _Cell(value_34)
        value_36 = local_t2p_l3155_6f830824e2_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_37, True)
        value_39 = value_38
        value_40 = local_t2p_l3145_8fe8ab4370_1
        local_t2p_l3156_e573643a58_40 = value_40
        value_42 = local_t2p_l3156_e573643a58_40
        value_43 = "getSize"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
        local_t2p_l3157_c341b06b76_45 = value_45
        value_47 = local_t2p_l3156_e573643a58_40
        value_48 = local_t2p_l3157_c341b06b76_45
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
        local_t2p_l3158_8691571d4f_49 = value_49
        value_51 = local_t2p_l3158_8691571d4f_49
        value_52 = local_t2p_l3156_e573643a58_40
        value_53 = local_t2p_l3157_c341b06b76_45
        value_54 = _Vector([], 0)
        local_t2p_l3159_1899719eaf_54 = _Cell(value_54)
        value_56 = local_t2p_l3159_1899719eaf_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_57, True)
        value_59 = value_58
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_39, value_59, True)
        value_61 = local_t2p_l3145_8fe8ab4370_1
        local_t2p_l3160_2ef7bd4e38_61 = value_61
        value_63 = local_t2p_l3160_2ef7bd4e38_61
        value_64 = "getScrollOffset"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_63, value_65, True)
        local_t2p_l3161_8ef69239fd_66 = value_66
        value_68 = local_t2p_l3160_2ef7bd4e38_61
        value_69 = local_t2p_l3161_8ef69239fd_66
        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_69, True)
        local_t2p_l3162_cce26b36bb_70 = value_70
        value_72 = local_t2p_l3162_cce26b36bb_70
        value_73 = local_t2p_l3160_2ef7bd4e38_61
        value_74 = local_t2p_l3161_8ef69239fd_66
        value_75 = _Vector([], 0)
        local_t2p_l3163_557b80c921_75 = _Cell(value_75)
        value_77 = local_t2p_l3163_557b80c921_75
        value_78 = value_77
        value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_73, value_74, value_78, True)
        value_80 = value_79
        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_60, value_80, True)
        value_82 = _Cell(value_81)
        value_83 = 0.0
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_83,))
        value_85 = _Cell(value_84)
        value_86 = _Vector([value_82, value_85], 2)
        local_t2p_l3164_ac9d3cfd14_86 = _Cell(value_86)
        value_88 = local_t2p_l3164_ac9d3cfd14_86
        value_89 = value_88
        value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_89, True)
        value_91 = value_90
        return value_91
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_92
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61(state, local_t2p_l3165_b1fa7984a6_0, local_t2p_l3166_51f7872747_1, local_t2p_l3167_bb8f56a009_2, local_t2p_l3168_2214c4ec3c_3, local_t2p_l3169_a3689205f2_4, local_t2p_l3170_ad4b4d301a_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61"
    if not _by_value:
        local_t2p_l3165_b1fa7984a6_0 = local_t2p_l3165_b1fa7984a6_0._value if not local_t2p_l3165_b1fa7984a6_0._state else local_t2p_l3165_b1fa7984a6_0.get()
        local_t2p_l3166_51f7872747_1 = local_t2p_l3166_51f7872747_1._value if not local_t2p_l3166_51f7872747_1._state else local_t2p_l3166_51f7872747_1.get()
        local_t2p_l3167_bb8f56a009_2 = local_t2p_l3167_bb8f56a009_2._value if not local_t2p_l3167_bb8f56a009_2._state else local_t2p_l3167_bb8f56a009_2.get()
        local_t2p_l3168_2214c4ec3c_3 = local_t2p_l3168_2214c4ec3c_3._value if not local_t2p_l3168_2214c4ec3c_3._state else local_t2p_l3168_2214c4ec3c_3.get()
        local_t2p_l3170_ad4b4d301a_5 = local_t2p_l3170_ad4b4d301a_5._value if not local_t2p_l3170_ad4b4d301a_5._state else local_t2p_l3170_ad4b4d301a_5.get()
    try:
        value_7 = local_t2p_l3165_b1fa7984a6_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3166_51f7872747_1
        value_10 = local_t2p_l3170_ad4b4d301a_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3167_bb8f56a009_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3168_2214c4ec3c_3
        value_15 = _Cell(value_14)
        value_16 = fn_chunk_react_virtual_mjs_t2p_fn_24102____b8b5064aff(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5 = False
def fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5(state, local_t2p_l3352_6ac09cb387_0, local_t2p_l3353_2216a74225_1, local_t2p_l3354_ea9d3c9293_2, local_t2p_l3355_5d9054c667_3, local_t2p_l3356_34d34071fc_4, local_t2p_l3357_685f156751_5, local_t2p_l3358_55690b623f_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5"
    if not _by_value:
        local_t2p_l3353_2216a74225_1 = local_t2p_l3353_2216a74225_1._value if not local_t2p_l3353_2216a74225_1._state else local_t2p_l3353_2216a74225_1.get()
        local_t2p_l3358_55690b623f_6 = local_t2p_l3358_55690b623f_6._value if not local_t2p_l3358_55690b623f_6._state else local_t2p_l3358_55690b623f_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_25863____a10a1274a5 = True
    try:
        value_8 = local_t2p_l3358_55690b623f_6
        local_t2p_l3359_d84bfcad38_8 = value_8
        value_10 = local_t2p_l3359_d84bfcad38_8
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
        if value_12:
            value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l3360_c1c6c3d2ea_14 = value_14
            value_16 = local_t2p_l3360_c1c6c3d2ea_14
            value_17 = value_16
            value_13 = value_17
        else:
            value_18 = local_t2p_l3359_d84bfcad38_8
            value_13 = value_18
        value_19 = value_13
        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_19, True)
        local_t2p_l3361_8882c635ea_20 = value_20
        value_22 = local_t2p_l3361_8882c635ea_20
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "align", True)
        local_t2p_l3362_08d795fbff_23 = value_23
        value_25 = local_t2p_l3362_08d795fbff_23
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = _storage._equal_e18b50ad06c684(value_25, value_26)
        if value_27:
            value_29 = "auto"
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            value_28 = value_30
        else:
            value_31 = local_t2p_l3362_08d795fbff_23
            value_28 = value_31
        value_32 = value_28
        local_t2p_l3363_e13e180e3d_32 = value_32
        value_34 = local_t2p_l3361_8882c635ea_20
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "behavior", True)
        local_t2p_l3364_5f23bf9acb_35 = value_35
        value_37 = local_t2p_l3364_5f23bf9acb_35
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_39 = _storage._equal_e18b50ad06c684(value_37, value_38)
        if value_39:
            value_41 = "auto"
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
            value_40 = value_42
        else:
            value_43 = local_t2p_l3364_5f23bf9acb_35
            value_40 = value_43
        value_44 = value_40
        local_t2p_l3365_7063b1b2c3_44 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "offsetInfo", False, True)
        local_t2p_l3366_581440afe5_46 = value_46
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "offset", False, True)
        local_t2p_l3367_be212fd8c5_48 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "align", False, True)
        local_t2p_l3368_dc984f49db_50 = value_50
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "now", False, True)
        local_t2p_l3369_acfb73e2cc_52 = value_52
        value_54 = local_t2p_l3353_2216a74225_1
        local_t2p_l3370_96cb4c03b2_54 = value_54
        value_56 = "_iosDeferredAdjustment"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        local_t2p_l3371_166bbca1dc_57 = value_57
        value_59 = 0.0
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
        local_t2p_l3372_531656af22_60 = value_60
        value_62 = local_t2p_l3370_96cb4c03b2_54
        value_63 = local_t2p_l3371_166bbca1dc_57
        value_64 = local_t2p_l3372_531656af22_60
        value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_62, value_63, value_64, True, True)
        value_66 = local_t2p_l3372_531656af22_60
        value_67 = value_66
        value_68 = value_67
        value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l3373_b24b03fb94_69 = value_69
        value_71 = local_t2p_l3373_b24b03fb94_69
        value_72 = "max"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_73, True)
        local_t2p_l3374_81d8bdd079_74 = value_74
        value_76 = local_t2p_l3373_b24b03fb94_69
        value_77 = local_t2p_l3374_81d8bdd079_74
        value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_76, value_77, True)
        local_t2p_l3375_6890180c13_78 = value_78
        value_80 = local_t2p_l3375_6890180c13_78
        value_81 = local_t2p_l3373_b24b03fb94_69
        value_82 = local_t2p_l3374_81d8bdd079_74
        value_83 = 0.0
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_83,))
        value_85 = _Cell(value_84)
        def value_86():
            nonlocal local_t2p_l3353_2216a74225_1, local_t2p_l3358_55690b623f_6
            value_87 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
            local_t2p_l3376_4739abbcce_87 = value_87
            value_89 = local_t2p_l3376_4739abbcce_87
            value_90 = "min"
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
            local_t2p_l3377_341d354dee_92 = value_92
            value_94 = local_t2p_l3376_4739abbcce_87
            value_95 = local_t2p_l3377_341d354dee_92
            value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
            local_t2p_l3378_58aed99cc7_96 = value_96
            value_98 = local_t2p_l3378_58aed99cc7_96
            value_99 = local_t2p_l3376_4739abbcce_87
            value_100 = local_t2p_l3377_341d354dee_92
            value_101 = local_t2p_l3357_685f156751_5._value if not local_t2p_l3357_685f156751_5._state else local_t2p_l3357_685f156751_5.get()
            value_102 = _Cell(value_101)
            value_103 = local_t2p_l3353_2216a74225_1
            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "options", True)
            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "count", True)
            value_106 = 1.0
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_106,))
            value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_105, value_107, True)
            value_109 = _Cell(value_108)
            value_110 = _Vector([value_102, value_109], 2)
            local_t2p_l3379_48cb190f7e_110 = _Cell(value_110)
            value_112 = local_t2p_l3379_48cb190f7e_110
            value_113 = value_112
            value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_113, True)
            value_115 = value_114
            return value_115
        value_116 = value_86()
        value_117 = _Cell(value_116)
        value_118 = _Vector([value_85, value_117], 2)
        local_t2p_l3380_1cb33f4ac3_118 = _Cell(value_118)
        value_120 = local_t2p_l3380_1cb33f4ac3_118
        value_121 = value_120
        value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_80, value_81, value_82, value_121, True)
        value_123 = value_122
        local_t2p_l3381_f96a8287c5_123 = value_123
        value_125 = local_t2p_l3381_f96a8287c5_123
        local_t2p_l3357_685f156751_5._value = value_125
        local_t2p_l3357_685f156751_5._state = 0
        value_126 = local_t2p_l3381_f96a8287c5_123
        value_127 = value_126
        value_128 = value_127
        value_129 = local_t2p_l3366_581440afe5_46
        value_130 = local_t2p_l3353_2216a74225_1
        local_t2p_l3382_7dea389c6c_130 = value_130
        value_132 = local_t2p_l3382_7dea389c6c_130
        value_133 = "getOffsetForIndex"
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
        value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_132, value_134, True)
        local_t2p_l3383_f5da89935e_135 = value_135
        value_137 = local_t2p_l3382_7dea389c6c_130
        value_138 = local_t2p_l3383_f5da89935e_135
        value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_137, value_138, True)
        local_t2p_l3384_6e52bfec22_139 = value_139
        value_141 = local_t2p_l3384_6e52bfec22_139
        value_142 = local_t2p_l3382_7dea389c6c_130
        value_143 = local_t2p_l3383_f5da89935e_135
        value_144 = local_t2p_l3357_685f156751_5._value if not local_t2p_l3357_685f156751_5._state else local_t2p_l3357_685f156751_5.get()
        value_145 = _Cell(value_144)
        value_146 = local_t2p_l3363_e13e180e3d_32
        value_147 = _Cell(value_146)
        value_148 = _Vector([value_145, value_147], 2)
        local_t2p_l3385_0b80a254b6_148 = _Cell(value_148)
        value_150 = local_t2p_l3385_0b80a254b6_148
        value_151 = value_150
        value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_141, value_142, value_143, value_151, True)
        value_153 = value_152
        value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_153, True)
        value_155 = local_t2p_l3366_581440afe5_46
        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
        value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_156, True)
        value_158 = not (value_157)
        value_159 = value_158
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
        if value_161:
            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_162)
        else:
            pass
        value_163 = local_t2p_l3366_581440afe5_46
        value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163, True)
        value_165 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_164, True)
        local_t2p_l3386_3f66ed46ab_165 = value_165
        value_167 = local_t2p_l3367_be212fd8c5_48
        local_t2p_l3387_ae16cd964f_167 = _Cell(None, False)
        value_169 = None
        try:
            try:
                value_171 = local_t2p_l3386_3f66ed46ab_165
                value_172 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_171, 0.0, True)
                local_t2p_l3387_ae16cd964f_167._value = value_172
                local_t2p_l3387_ae16cd964f_167._state = 0
            except _Thrown as value_170:
                if value_170.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l3388_65cb7297a8_172 = _Cell(value_170.value)
                    value_174 = None
                    try:
                        try:
                            def value_176():
                                nonlocal local_t2p_l3353_2216a74225_1, local_t2p_l3358_55690b623f_6
                                value_177 = None
                                try:
                                    try:
                                        value_179 = local_t2p_l3386_3f66ed46ab_165
                                        value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_179, True)
                                    except _Thrown as value_178:
                                        if value_178.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l3389_fb5bc52b41_180 = _Cell(value_178.value)
                                        else:
                                            raise
                                except BaseException as value_178:
                                    value_177 = value_178
                                if not isinstance(value_177, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_177):
                                            pass
                                    except BaseException as value_178:
                                        value_177 = value_178
                                if value_177 is not None:
                                    raise value_177
                            value_176()
                        except _Thrown as value_175:
                            if value_175.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l3390_22cc3b2b6c_181 = _Cell(value_175.value)
                            else:
                                raise
                    except BaseException as value_175:
                        value_174 = value_175
                    if not isinstance(value_174, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_174):
                                pass
                        except BaseException as value_175:
                            value_174 = value_175
                    if value_174 is not None:
                        raise value_174
                    value_183 = local_t2p_l3388_65cb7297a8_172._value if not local_t2p_l3388_65cb7297a8_172._state else local_t2p_l3388_65cb7297a8_172.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_183, True)
                else:
                    raise
        except BaseException as value_170:
            value_169 = value_170
        if not isinstance(value_169, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_169):
                    pass
            except BaseException as value_170:
                value_169 = value_170
        if value_169 is not None:
            raise value_169
        value_184 = local_t2p_l3387_ae16cd964f_167._value if not local_t2p_l3387_ae16cd964f_167._state else local_t2p_l3387_ae16cd964f_167.get()
        value_185 = value_184
        value_186 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_185, True)
        value_187 = local_t2p_l3368_dc984f49db_50
        local_t2p_l3391_4244a32e07_187 = _Cell(None, False)
        value_189 = None
        try:
            try:
                value_191 = local_t2p_l3386_3f66ed46ab_165
                value_192 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_191, 1.0, True)
                local_t2p_l3391_4244a32e07_187._value = value_192
                local_t2p_l3391_4244a32e07_187._state = 0
            except _Thrown as value_190:
                if value_190.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l3392_6f6c32a0a2_192 = _Cell(value_190.value)
                    value_194 = None
                    try:
                        try:
                            def value_196():
                                nonlocal local_t2p_l3353_2216a74225_1, local_t2p_l3358_55690b623f_6
                                value_197 = None
                                try:
                                    try:
                                        value_199 = local_t2p_l3386_3f66ed46ab_165
                                        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_199, True)
                                    except _Thrown as value_198:
                                        if value_198.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l3393_5dce145151_200 = _Cell(value_198.value)
                                        else:
                                            raise
                                except BaseException as value_198:
                                    value_197 = value_198
                                if not isinstance(value_197, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_197):
                                            pass
                                    except BaseException as value_198:
                                        value_197 = value_198
                                if value_197 is not None:
                                    raise value_197
                            value_196()
                        except _Thrown as value_195:
                            if value_195.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l3394_baffc59724_201 = _Cell(value_195.value)
                            else:
                                raise
                    except BaseException as value_195:
                        value_194 = value_195
                    if not isinstance(value_194, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_194):
                                pass
                        except BaseException as value_195:
                            value_194 = value_195
                    if value_194 is not None:
                        raise value_194
                    value_203 = local_t2p_l3392_6f6c32a0a2_192._value if not local_t2p_l3392_6f6c32a0a2_192._state else local_t2p_l3392_6f6c32a0a2_192.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_203, True)
                else:
                    raise
        except BaseException as value_190:
            value_189 = value_190
        if not isinstance(value_189, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_189):
                    pass
            except BaseException as value_190:
                value_189 = value_190
        if value_189 is not None:
            raise value_189
        value_204 = local_t2p_l3391_4244a32e07_187._value if not local_t2p_l3391_4244a32e07_187._state else local_t2p_l3391_4244a32e07_187.get()
        value_205 = value_204
        value_206 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_187, value_205, True)
        value_207 = local_t2p_l3386_3f66ed46ab_165
        value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_207, 2.0, True)
        value_209 = local_t2p_l3369_acfb73e2cc_52
        value_210 = local_t2p_l3353_2216a74225_1
        local_t2p_l3395_8038c18e66_210 = value_210
        value_212 = local_t2p_l3395_8038c18e66_210
        value_213 = "now"
        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
        value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_212, value_214, True)
        local_t2p_l3396_14d7c2dad8_215 = value_215
        value_217 = local_t2p_l3395_8038c18e66_210
        value_218 = local_t2p_l3396_14d7c2dad8_215
        value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_217, value_218, True)
        local_t2p_l3397_1473bcac19_219 = value_219
        value_221 = local_t2p_l3397_1473bcac19_219
        value_222 = local_t2p_l3395_8038c18e66_210
        value_223 = local_t2p_l3396_14d7c2dad8_215
        value_224 = _Vector([], 0)
        local_t2p_l3398_792d8bd1de_224 = _Cell(value_224)
        value_226 = local_t2p_l3398_792d8bd1de_224
        value_227 = value_226
        value_228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_221, value_222, value_223, value_227, True)
        value_229 = value_228
        value_230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_229, True)
        value_231 = local_t2p_l3353_2216a74225_1
        local_t2p_l3399_1233cb1172_231 = value_231
        value_233 = "scrollState"
        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
        local_t2p_l3400_32e76cf25c_234 = value_234
        value_236 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3401_8f31919b13_236 = value_236
        value_238 = local_t2p_l3401_8f31919b13_236
        value_239 = local_t2p_l3357_685f156751_5._value if not local_t2p_l3357_685f156751_5._state else local_t2p_l3357_685f156751_5.get()
        value_240 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_238, "index", value_239, True)
        value_241 = local_t2p_l3401_8f31919b13_236
        value_242 = local_t2p_l3368_dc984f49db_50
        value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242, True)
        value_244 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_241, "align", value_243, True)
        value_245 = local_t2p_l3401_8f31919b13_236
        value_246 = local_t2p_l3365_7063b1b2c3_44
        value_247 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_245, "behavior", value_246, True)
        value_248 = local_t2p_l3401_8f31919b13_236
        value_249 = local_t2p_l3369_acfb73e2cc_52
        value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249, True)
        value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_248, "startedAt", value_250, True)
        value_252 = local_t2p_l3401_8f31919b13_236
        value_253 = local_t2p_l3367_be212fd8c5_48
        value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
        value_255 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_252, "lastTargetOffset", value_254, True)
        value_256 = local_t2p_l3401_8f31919b13_236
        value_257 = 0.0
        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_257,))
        value_259 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_256, "stableFrames", value_258, True)
        value_260 = local_t2p_l3401_8f31919b13_236
        value_261 = value_260
        local_t2p_l3402_2ace61ff1a_261 = value_261
        value_263 = local_t2p_l3399_1233cb1172_231
        value_264 = local_t2p_l3400_32e76cf25c_234
        value_265 = local_t2p_l3402_2ace61ff1a_261
        value_266 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_263, value_264, value_265, True, True)
        value_267 = local_t2p_l3402_2ace61ff1a_261
        value_268 = value_267
        value_269 = value_268
        value_270 = local_t2p_l3353_2216a74225_1
        local_t2p_l3403_788eb3bf76_270 = value_270
        value_272 = local_t2p_l3403_788eb3bf76_270
        value_273 = "_scrollToOffset"
        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
        value_275 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_272, value_274, True)
        local_t2p_l3404_2dad1aeb62_275 = value_275
        value_277 = local_t2p_l3403_788eb3bf76_270
        value_278 = local_t2p_l3404_2dad1aeb62_275
        value_279 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_277, value_278, True)
        local_t2p_l3405_f997643c6c_279 = value_279
        value_281 = local_t2p_l3405_f997643c6c_279
        value_282 = local_t2p_l3403_788eb3bf76_270
        value_283 = local_t2p_l3404_2dad1aeb62_275
        value_284 = local_t2p_l3367_be212fd8c5_48
        value_285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_284, True)
        value_286 = _Cell(value_285)
        value_287 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3406_c12c44ca88_287 = value_287
        value_289 = local_t2p_l3406_c12c44ca88_287
        value_290 = 0.0
        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_290,))
        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_293 = value_292
        value_294 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_289, "adjustments", value_293, True)
        value_295 = local_t2p_l3406_c12c44ca88_287
        value_296 = local_t2p_l3365_7063b1b2c3_44
        value_297 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_295, "behavior", value_296, True)
        value_298 = local_t2p_l3406_c12c44ca88_287
        value_299 = value_298
        value_300 = _Cell(value_299)
        value_301 = _Vector([value_286, value_300], 2)
        local_t2p_l3407_f5d51500ec_301 = _Cell(value_301)
        value_303 = local_t2p_l3407_f5d51500ec_301
        value_304 = value_303
        value_305 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_281, value_282, value_283, value_304, True)
        value_306 = value_305
        value_307 = local_t2p_l3353_2216a74225_1
        local_t2p_l3408_40c663f92a_307 = value_307
        value_309 = local_t2p_l3408_40c663f92a_307
        value_310 = "scheduleScrollReconcile"
        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
        value_312 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_309, value_311, True)
        local_t2p_l3409_a6a836600f_312 = value_312
        value_314 = local_t2p_l3408_40c663f92a_307
        value_315 = local_t2p_l3409_a6a836600f_312
        value_316 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_314, value_315, True)
        local_t2p_l3410_43978669da_316 = value_316
        value_318 = local_t2p_l3410_43978669da_316
        value_319 = local_t2p_l3408_40c663f92a_307
        value_320 = local_t2p_l3409_a6a836600f_312
        value_321 = _Vector([], 0)
        local_t2p_l3411_f8a4dfd30d_321 = _Cell(value_321)
        value_323 = local_t2p_l3411_f8a4dfd30d_321
        value_324 = value_323
        value_325 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_318, value_319, value_320, value_324, True)
        value_326 = value_325
        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_327)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15 = False
def fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15(state, local_t2p_l3626_9d2a422864_0, local_t2p_l3627_c185ecb962_1, local_t2p_l3628_5ae8be89c7_2, local_t2p_l3629_ce6487c007_3, local_t2p_l3630_e3c8b6b895_4, local_t2p_l3631_2d6d5712d1_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15"
    if not _by_value:
        local_t2p_l3626_9d2a422864_0 = local_t2p_l3626_9d2a422864_0._value if not local_t2p_l3626_9d2a422864_0._state else local_t2p_l3626_9d2a422864_0.get()
        local_t2p_l3627_c185ecb962_1 = local_t2p_l3627_c185ecb962_1._value if not local_t2p_l3627_c185ecb962_1._state else local_t2p_l3627_c185ecb962_1.get()
        local_t2p_l3628_5ae8be89c7_2 = local_t2p_l3628_5ae8be89c7_2._value if not local_t2p_l3628_5ae8be89c7_2._state else local_t2p_l3628_5ae8be89c7_2.get()
        local_t2p_l3629_ce6487c007_3 = local_t2p_l3629_ce6487c007_3._value if not local_t2p_l3629_ce6487c007_3._state else local_t2p_l3629_ce6487c007_3.get()
        local_t2p_l3631_2d6d5712d1_5 = local_t2p_l3631_2d6d5712d1_5._value if not local_t2p_l3631_2d6d5712d1_5._state else local_t2p_l3631_2d6d5712d1_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15, unit_51fda80c043a, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15 = True
    try:
        value_7 = local_t2p_l3626_9d2a422864_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3627_c185ecb962_1
        value_10 = local_t2p_l3631_2d6d5712d1_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3628_5ae8be89c7_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3629_ce6487c007_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l3631_2d6d5712d1_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l3631_2d6d5712d1_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_27900____c3d3006b63(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc = False
def fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc(state, local_t2p_l3980_581f2bddc1_0, local_t2p_l3981_f7533ad76f_1, local_t2p_l3982_61b35f3fc7_2, local_t2p_l3983_71d9c1128d_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc"
    if not _by_value:
        local_t2p_l3980_581f2bddc1_0 = local_t2p_l3980_581f2bddc1_0._value if not local_t2p_l3980_581f2bddc1_0._state else local_t2p_l3980_581f2bddc1_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32117____e5884eaddc = True
    try:
        value_5 = local_t2p_l3980_581f2bddc1_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a = False
def fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a(state, local_t2p_l4025_1d416618bb_0, local_t2p_l4026_e2bfe6575d_1, local_t2p_l4027_06e90fddc7_2, local_t2p_l4028_2bf7fb68eb_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a"
    if not _by_value:
        local_t2p_l4025_1d416618bb_0 = local_t2p_l4025_1d416618bb_0._value if not local_t2p_l4025_1d416618bb_0._state else local_t2p_l4025_1d416618bb_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32274____c876f7b41a = True
    try:
        value_5 = local_t2p_l4025_1d416618bb_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620 = False
def fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620(state, local_t2p_l4056_12623a10cc_0, local_t2p_l4057_35ee98e49d_1, local_t2p_l4058_cfe44d823d_2, local_t2p_l4059_9db3ad12ef_3, local_t2p_l4060_46f81bb8cd_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620"
    if not _by_value:
        local_t2p_l4056_12623a10cc_0 = local_t2p_l4056_12623a10cc_0._value if not local_t2p_l4056_12623a10cc_0._state else local_t2p_l4056_12623a10cc_0.get()
        local_t2p_l4057_35ee98e49d_1 = local_t2p_l4057_35ee98e49d_1._value if not local_t2p_l4057_35ee98e49d_1._state else local_t2p_l4057_35ee98e49d_1.get()
        local_t2p_l4058_cfe44d823d_2 = local_t2p_l4058_cfe44d823d_2._value if not local_t2p_l4058_cfe44d823d_2._state else local_t2p_l4058_cfe44d823d_2.get()
        local_t2p_l4060_46f81bb8cd_4 = local_t2p_l4060_46f81bb8cd_4._value if not local_t2p_l4060_46f81bb8cd_4._state else local_t2p_l4060_46f81bb8cd_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620, unit_010ddc700f9b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620 = True
    try:
        value_6 = local_t2p_l4056_12623a10cc_0
        value_7 = local_t2p_l4060_46f81bb8cd_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4057_35ee98e49d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4058_cfe44d823d_2
        value_12 = _Cell(value_11)
        value_13 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_32403____c6f242467f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf = False
def fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf(state, local_t2p_l4070_40d2ace36c_0, local_t2p_l4071_2377af97a7_1, local_t2p_l4072_bce473fbbd_2, local_t2p_l4073_a82ea8eb1b_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf"
    if not _by_value:
        local_t2p_l4070_40d2ace36c_0 = local_t2p_l4070_40d2ace36c_0._value if not local_t2p_l4070_40d2ace36c_0._state else local_t2p_l4070_40d2ace36c_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32480____44aa7498bf = True
    try:
        value_5 = local_t2p_l4070_40d2ace36c_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value
