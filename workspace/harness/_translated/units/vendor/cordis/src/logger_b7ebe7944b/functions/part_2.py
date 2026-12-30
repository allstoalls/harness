# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1443__f28eb8dfc1 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_1443__f28eb8dfc1(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_1443__f28eb8dfc1"
    if not _by_value:
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1443__f28eb8dfc1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1443__f28eb8dfc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1443__f28eb8dfc1 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l60_9f8a8b22eb_5 = value_5
        value_7 = local_t2p_l60_9f8a8b22eb_5
        value_8 = "trunc"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l61_2f58a2b6a6_10 = value_10
        value_12 = local_t2p_l60_9f8a8b22eb_5
        value_13 = local_t2p_l61_2f58a2b6a6_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l62_b3013a9588_14 = value_14
        value_16 = local_t2p_l62_b3013a9588_14
        value_17 = local_t2p_l60_9f8a8b22eb_5
        value_18 = local_t2p_l61_2f58a2b6a6_10
        value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = local_t2p_l59_1390630493_3
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l63_db453540ac_23 = _Cell(value_23)
        value_25 = local_t2p_l63_db453540ac_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_26, "Number", True, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l64_adcd6ff785_29 = _Cell(value_29)
        value_31 = local_t2p_l64_adcd6ff785_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_32, True)
        value_34 = value_33
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, local_t2p_l125_dfc203f750_2, local_t2p_l126_a538c967b7_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
        local_t2p_l124_90f030d837_1 = local_t2p_l124_90f030d837_1._value if not local_t2p_l124_90f030d837_1._state else local_t2p_l124_90f030d837_1.get()
        local_t2p_l126_a538c967b7_3 = local_t2p_l126_a538c967b7_3._value if not local_t2p_l126_a538c967b7_3._state else local_t2p_l126_a538c967b7_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697, unit_51fda80c043a, unit_e95ef6fe38c5
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_b as unit_e95ef6fe38c5
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697 = True
    try:
        value_5 = local_t2p_l126_a538c967b7_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l123_b768544202_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l124_90f030d837_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l126_a538c967b7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l126_a538c967b7_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l126_a538c967b7_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_fn_1610__9d5f2a0b9d(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4983__b59f043cf2 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_4983__b59f043cf2(state, local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2, local_t2p_l273_599ca134c8_3, local_t2p_l274_814c01004e_4, local_t2p_l275_13f950b6f8_5, local_t2p_l276_55f02fefb6_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_4983__b59f043cf2"
    if not _by_value:
        local_t2p_l271_bf8de92c10_1 = local_t2p_l271_bf8de92c10_1._value if not local_t2p_l271_bf8de92c10_1._state else local_t2p_l271_bf8de92c10_1.get()
        local_t2p_l272_de3e04135b_2 = local_t2p_l272_de3e04135b_2._value if not local_t2p_l272_de3e04135b_2._state else local_t2p_l272_de3e04135b_2.get()
        local_t2p_l276_55f02fefb6_6 = local_t2p_l276_55f02fefb6_6._value if not local_t2p_l276_55f02fefb6_6._state else local_t2p_l276_55f02fefb6_6.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4983__b59f043cf2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4983__b59f043cf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4983__b59f043cf2 = True
    try:
        value_8 = local_t2p_l271_bf8de92c10_1
        local_t2p_l277_0aa4415d08_8 = value_8
        value_10 = local_t2p_l277_0aa4415d08_8
        value_11 = local_t2p_l272_de3e04135b_2
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_11, True)
        local_t2p_l278_ed361bf816_12 = value_12
        value_14 = local_t2p_l277_0aa4415d08_8
        value_15 = local_t2p_l278_ed361bf816_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l279_6d31a1df08_16 = value_16
        value_18 = local_t2p_l279_6d31a1df08_16
        value_19 = local_t2p_l277_0aa4415d08_8
        value_20 = local_t2p_l278_ed361bf816_12
        value_21 = local_t2p_l276_55f02fefb6_6
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l280_ccb2842d97_23 = _Cell(value_23)
        value_25 = local_t2p_l280_ccb2842d97_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_method_4_c9e164cd0c = False
def fn_vendor_cordis_src_logger_ts_t2p_method_4_c9e164cd0c(state, local_t2p_l344_14dfc5db96_0, local_t2p_l345_3f7dd99a61_1, local_t2p_l346_6915abd1f2_2, local_t2p_l347_8684e3be51_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_method_4_c9e164cd0c"
    if not _by_value:
        local_t2p_l344_14dfc5db96_0 = local_t2p_l344_14dfc5db96_0._value if not local_t2p_l344_14dfc5db96_0._state else local_t2p_l344_14dfc5db96_0.get()
        local_t2p_l345_3f7dd99a61_1 = local_t2p_l345_3f7dd99a61_1._value if not local_t2p_l345_3f7dd99a61_1._state else local_t2p_l345_3f7dd99a61_1.get()
        local_t2p_l346_6915abd1f2_2 = local_t2p_l346_6915abd1f2_2._value if not local_t2p_l346_6915abd1f2_2._state else local_t2p_l346_6915abd1f2_2.get()
        local_t2p_l347_8684e3be51_3 = local_t2p_l347_8684e3be51_3._value if not local_t2p_l347_8684e3be51_3._state else local_t2p_l347_8684e3be51_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_method_4_c9e164cd0c, unit_218395ffc2aa, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_method_4_c9e164cd0c:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_method_4_c9e164cd0c = True
    try:
        value_5 = local_t2p_l344_14dfc5db96_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l345_3f7dd99a61_1
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l346_6915abd1f2_2
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l347_8684e3be51_3
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                value_19 = capture2._value if not capture2._state else capture2.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture3._value if not capture3._state else capture3.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                return value_13(value_15, value_18, value_21, value_24)
            return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_call_460_d5447ebdc4), (state, capture0, capture1, capture2, capture3,))
        value_25 = value_13(value_6, value_8, value_10, value_12)
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_25, True)
        return value_26
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value
