# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd, unit_065c0f55de4e, unit_11ed6c08da3e, unit_5f1acd6a945c, unit_adc6ddd27694, unit_cb6cd422308a, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd = True
    try:
        value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d(state)
            def clone():
                return value_2()
            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "ValidationError", value_1, "ValidationError_773", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005(state)
            def clone():
                return value_7()
            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_55f1e16005), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "resolveConfig", value_6, "resolveConfig_2770", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77(state)
            def clone():
                return value_12()
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "FiberError", value_11, "FiberError_6337", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704(state)
            def clone():
                return value_17()
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_export_ve_207dc07704), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Fiber", value_16, "Fiber_7216", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_5, value_10, value_15, value_20], 4)
        local_t2p_l110_ea352cdc7a_21 = _Cell(value_21)
        value_23 = local_t2p_l110_ea352cdc7a_21
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403"
    if not _by_value:
        local_t2p_l162_8080691cd2_0 = local_t2p_l162_8080691cd2_0._value if not local_t2p_l162_8080691cd2_0._state else local_t2p_l162_8080691cd2_0.get()
        local_t2p_l163_2b47db7f96_1 = local_t2p_l163_2b47db7f96_1._value if not local_t2p_l163_2b47db7f96_1._state else local_t2p_l163_2b47db7f96_1.get()
        local_t2p_l164_eedf7b2887_2 = local_t2p_l164_eedf7b2887_2._value if not local_t2p_l164_eedf7b2887_2._state else local_t2p_l164_eedf7b2887_2.get()
        local_t2p_l165_e9f40e69ab_3 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403, unit_51fda80c043a, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3640b50403 = True
    try:
        value_5 = local_t2p_l162_8080691cd2_0
        value_6 = local_t2p_l164_eedf7b2887_2
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l163_2b47db7f96_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l165_e9f40e69ab_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9(state, value_5, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a"
    if not _by_value:
        local_t2p_l253_976a7ba71d_1 = local_t2p_l253_976a7ba71d_1._value if not local_t2p_l253_976a7ba71d_1._state else local_t2p_l253_976a7ba71d_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a = True
    try:
        value_3 = local_t2p_l253_976a7ba71d_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "state", True)
        value_5 = 1.0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        local_t2p_l254_9eb1c5a67d_9 = value_9
        value_11 = local_t2p_l254_9eb1c5a67d_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l254_9eb1c5a67d_9
            value_13 = value_14
        else:
            value_15 = local_t2p_l253_976a7ba71d_1
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "state", True)
            value_17 = 2.0
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_16, value_18, True)
            value_20 = value_19
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
            value_13 = value_21
        value_22 = value_13
        return value_22
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447(state, local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447"
    if not _by_value:
        local_t2p_l274_814c01004e_1 = local_t2p_l274_814c01004e_1._value if not local_t2p_l274_814c01004e_1._state else local_t2p_l274_814c01004e_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447, unit_73e301235121, unit_a3f5c78ce292, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_7069bcb447 = True
    try:
        value_3 = local_t2p_l274_814c01004e_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "isLive", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        value_6 = not (value_5)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_10 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f
            value_10 = value_10._value if not value_10._state else value_10.get()
            value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "FiberError", True)
            value_12 = "NOT_LIVE"
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            value_14 = _Cell(value_13)
            value_15 = _Vector([value_14], 1)
            local_t2p_l275_13f950b6f8_15 = _Cell(value_15)
            value_17 = local_t2p_l275_13f950b6f8_15
            value_18 = value_17
            value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_11, value_18, True)
            raise _Thrown("_exception_e18b50ad06c684", value_19, True)
        else:
            pass
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_20)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f(state, local_t2p_l279_6d31a1df08_0, local_t2p_l280_ccb2842d97_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f"
    if not _by_value:
        local_t2p_l280_ccb2842d97_1 = local_t2p_l280_ccb2842d97_1._value if not local_t2p_l280_ccb2842d97_1._state else local_t2p_l280_ccb2842d97_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_01ab0dbe3f = True
    try:
        value_3 = local_t2p_l280_ccb2842d97_1
        local_t2p_l281_864fd093f5_3 = value_3
        value_5 = local_t2p_l281_864fd093f5_3
        value_6 = "assertLive"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l282_eccd916f33_8 = value_8
        value_10 = local_t2p_l281_864fd093f5_3
        value_11 = local_t2p_l282_eccd916f33_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l283_a60f7df81f_12 = value_12
        value_14 = local_t2p_l283_a60f7df81f_12
        value_15 = local_t2p_l281_864fd093f5_3
        value_16 = local_t2p_l282_eccd916f33_8
        value_17 = _Vector([], 0)
        local_t2p_l284_dfa7d30a39_17 = _Cell(value_17)
        value_19 = local_t2p_l284_dfa7d30a39_17
        value_20 = value_19
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_20, True)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, local_t2p_l326_c078a6d1d4_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f"
    if not _by_value:
        local_t2p_l320_011cf9de93_0 = local_t2p_l320_011cf9de93_0._value if not local_t2p_l320_011cf9de93_0._state else local_t2p_l320_011cf9de93_0.get()
        local_t2p_l321_fbd27d887b_1 = local_t2p_l321_fbd27d887b_1._value if not local_t2p_l321_fbd27d887b_1._state else local_t2p_l321_fbd27d887b_1.get()
        local_t2p_l322_de35ee4485_2 = local_t2p_l322_de35ee4485_2._value if not local_t2p_l322_de35ee4485_2._state else local_t2p_l322_de35ee4485_2.get()
        local_t2p_l323_ed570822ba_3 = local_t2p_l323_ed570822ba_3._value if not local_t2p_l323_ed570822ba_3._state else local_t2p_l323_ed570822ba_3.get()
        local_t2p_l324_b4cf9a5979_4 = local_t2p_l324_b4cf9a5979_4._value if not local_t2p_l324_b4cf9a5979_4._state else local_t2p_l324_b4cf9a5979_4.get()
        local_t2p_l326_c078a6d1d4_6 = local_t2p_l326_c078a6d1d4_6._value if not local_t2p_l326_c078a6d1d4_6._state else local_t2p_l326_c078a6d1d4_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1467_b66b6a5d0f = True
    try:
        value_8 = local_t2p_l320_011cf9de93_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l321_fbd27d887b_1
        value_11 = local_t2p_l322_de35ee4485_2
        value_12 = local_t2p_l326_c078a6d1d4_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l323_ed570822ba_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l324_b4cf9a5979_4
        value_17 = _Cell(value_16)
        value_18 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_fn_14673__1c14dd074e(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, local_t2p_l361_5f6d7b4964_2, local_t2p_l362_879b73cb89_3, local_t2p_l363_609a962c3d_4, local_t2p_l364_986e6144f4_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716"
    if not _by_value:
        local_t2p_l360_0fb3d2e78f_1 = local_t2p_l360_0fb3d2e78f_1._value if not local_t2p_l360_0fb3d2e78f_1._state else local_t2p_l360_0fb3d2e78f_1.get()
        local_t2p_l364_986e6144f4_5 = local_t2p_l364_986e6144f4_5._value if not local_t2p_l364_986e6144f4_5._state else local_t2p_l364_986e6144f4_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716 = True
    try:
        value_7 = local_t2p_l364_986e6144f4_5
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = "function"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = local_t2p_l360_0fb3d2e78f_1
            local_t2p_l365_dc11485d25_17 = value_17
            value_19 = local_t2p_l365_dc11485d25_17
            value_20 = "collect"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
            local_t2p_l366_a68c10f84e_22 = value_22
            value_24 = local_t2p_l365_dc11485d25_17
            value_25 = local_t2p_l366_a68c10f84e_22
            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
            local_t2p_l367_14d9630820_26 = value_26
            value_28 = local_t2p_l367_14d9630820_26
            value_29 = local_t2p_l365_dc11485d25_17
            value_30 = local_t2p_l366_a68c10f84e_22
            value_31 = local_t2p_l364_986e6144f4_5
            value_32 = _Cell(value_31)
            value_33 = _Vector([value_32], 1)
            local_t2p_l368_362cc58a57_33 = _Cell(value_33)
            value_35 = local_t2p_l368_362cc58a57_33
            value_36 = value_35
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_36, True)
            value_38 = value_37
        else:
            value_39 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_40 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_39, "isNullable", "isNullable", True)
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_42 = local_t2p_l364_986e6144f4_5
            value_43 = _Cell(value_42)
            value_44 = _Vector([value_43], 1)
            local_t2p_l369_94f30f14f9_44 = _Cell(value_44)
            value_46 = local_t2p_l369_94f30f14f9_44
            value_47 = value_46
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_41, value_47, "isNullable", True, True)
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
            value_50 = not (value_49)
            value_51 = value_50
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
            if value_53:
                value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
                value_55 = "Invalid effect"
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                value_57 = _Cell(value_56)
                value_58 = _Vector([value_57], 1)
                local_t2p_l370_2b87c65c33_58 = _Cell(value_58)
                value_60 = local_t2p_l370_2b87c65c33_58
                value_61 = value_60
                value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_54, value_61, True)
                raise _Thrown("_exception_e18b50ad06c684", value_62, True)
            else:
                pass
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_63)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0(state, local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, local_t2p_l407_abe4c55afc_2, local_t2p_l408_0278637f05_3, local_t2p_l409_9f61996219_4, local_t2p_l410_988862de5b_5, local_t2p_l411_d1da75cbbd_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0"
    if not _by_value:
        local_t2p_l405_1e5446f27f_0 = local_t2p_l405_1e5446f27f_0._value if not local_t2p_l405_1e5446f27f_0._state else local_t2p_l405_1e5446f27f_0.get()
        local_t2p_l406_d8306e591d_1 = local_t2p_l406_d8306e591d_1._value if not local_t2p_l406_d8306e591d_1._state else local_t2p_l406_d8306e591d_1.get()
        local_t2p_l407_abe4c55afc_2 = local_t2p_l407_abe4c55afc_2._value if not local_t2p_l407_abe4c55afc_2._state else local_t2p_l407_abe4c55afc_2.get()
        local_t2p_l408_0278637f05_3 = local_t2p_l408_0278637f05_3._value if not local_t2p_l408_0278637f05_3._state else local_t2p_l408_0278637f05_3.get()
        local_t2p_l409_9f61996219_4 = local_t2p_l409_9f61996219_4._value if not local_t2p_l409_9f61996219_4._state else local_t2p_l409_9f61996219_4.get()
        local_t2p_l410_988862de5b_5 = local_t2p_l410_988862de5b_5._value if not local_t2p_l410_988862de5b_5._state else local_t2p_l410_988862de5b_5.get()
        local_t2p_l411_d1da75cbbd_6 = local_t2p_l411_d1da75cbbd_6._value if not local_t2p_l411_d1da75cbbd_6._state else local_t2p_l411_d1da75cbbd_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0, unit_5bbac5f8a3a6, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_0b1d0ba2a0 = True
    try:
        value_8 = local_t2p_l411_d1da75cbbd_6
        value_9 = local_t2p_l411_d1da75cbbd_6
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "result_16087", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "done", True)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_11, True)
        value_13 = local_t2p_l411_d1da75cbbd_6
        value_14 = local_t2p_l405_1e5446f27f_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l406_d8306e591d_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l407_abe4c55afc_2
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l408_0278637f05_3
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l409_9f61996219_4
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l410_988862de5b_5
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                value_30 = capture1._value if not capture1._state else capture1.get()
                value_31 = _Cell(value_30)
                value_32 = capture2._value if not capture2._state else capture2.get()
                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                value_34 = _Cell(value_33)
                value_35 = capture3._value if not capture3._state else capture3.get()
                value_36 = _Cell(value_35)
                value_37 = capture4._value if not capture4._state else capture4.get()
                value_38 = _Cell(value_37)
                value_39 = capture5._value if not capture5._state else capture5.get()
                value_40 = _Cell(value_39)
                return value_26(value_29, value_31, value_34, value_36, value_38, value_40)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_41 = value_26(value_15, value_17, value_19, value_21, value_23, value_25)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d(state, local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d = True
    _leaf_result = None
    value_5 = False
    value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_5,))
    _leaf_result = value_6
    return _leaf_result

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c(state, local_t2p_l725_4c74794d5e_0, local_t2p_l726_e7c44aaf9c_1, local_t2p_l727_e2574c6b2b_2, local_t2p_l728_caa1846780_3, local_t2p_l729_b24802e782_4, local_t2p_l730_a369769739_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c"
    if not _by_value:
        local_t2p_l725_4c74794d5e_0 = local_t2p_l725_4c74794d5e_0._value if not local_t2p_l725_4c74794d5e_0._state else local_t2p_l725_4c74794d5e_0.get()
        local_t2p_l726_e7c44aaf9c_1 = local_t2p_l726_e7c44aaf9c_1._value if not local_t2p_l726_e7c44aaf9c_1._state else local_t2p_l726_e7c44aaf9c_1.get()
        local_t2p_l727_e2574c6b2b_2 = local_t2p_l727_e2574c6b2b_2._value if not local_t2p_l727_e2574c6b2b_2._state else local_t2p_l727_e2574c6b2b_2.get()
        local_t2p_l728_caa1846780_3 = local_t2p_l728_caa1846780_3._value if not local_t2p_l728_caa1846780_3._state else local_t2p_l728_caa1846780_3.get()
        local_t2p_l730_a369769739_5 = local_t2p_l730_a369769739_5._value if not local_t2p_l730_a369769739_5._state else local_t2p_l730_a369769739_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c, unit_4d00454b338b
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c = True
    try:
        value_7 = local_t2p_l725_4c74794d5e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l726_e7c44aaf9c_1
        value_10 = local_t2p_l730_a369769739_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l727_e2574c6b2b_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l728_caa1846780_3
        value_15 = _Cell(value_14)
        value_16 = unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_fn_18933__746b357232(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161(state, local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1, local_t2p_l755_ee96717f92_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161"
    if not _by_value:
        local_t2p_l753_373fe7cb50_0 = local_t2p_l753_373fe7cb50_0._value if not local_t2p_l753_373fe7cb50_0._state else local_t2p_l753_373fe7cb50_0.get()
        local_t2p_l754_13cbea76dc_1 = local_t2p_l754_13cbea76dc_1._value if not local_t2p_l754_13cbea76dc_1._state else local_t2p_l754_13cbea76dc_1.get()
        local_t2p_l755_ee96717f92_2 = local_t2p_l755_ee96717f92_2._value if not local_t2p_l755_ee96717f92_2._state else local_t2p_l755_ee96717f92_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161, unit_11ed6c08da3e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_09ea778161 = True
    try:
        value_4 = local_t2p_l755_ee96717f92_2
        value_5 = local_t2p_l755_ee96717f92_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:18965:18971:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l755_ee96717f92_2
        value_9 = local_t2p_l753_373fe7cb50_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l754_13cbea76dc_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8(state, local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3, local_t2p_l889_49782b2e23_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8"
    if not _by_value:
        local_t2p_l886_1e2d09f06c_1 = local_t2p_l886_1e2d09f06c_1._value if not local_t2p_l886_1e2d09f06c_1._state else local_t2p_l886_1e2d09f06c_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8 = True
    try:
        value_6 = local_t2p_l886_1e2d09f06c_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a(state, local_t2p_l921_7b8cf40a5a_0, local_t2p_l922_ec6882db8b_1, local_t2p_l923_8eaca52f49_2, local_t2p_l924_90476d8159_3, local_t2p_l925_62f5dd8f2e_4, local_t2p_l926_b296909323_5, local_t2p_l927_7bd715d3ff_6, local_t2p_l928_9ea648a8e3_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a"
    if not _by_value:
        local_t2p_l921_7b8cf40a5a_0 = local_t2p_l921_7b8cf40a5a_0._value if not local_t2p_l921_7b8cf40a5a_0._state else local_t2p_l921_7b8cf40a5a_0.get()
        local_t2p_l922_ec6882db8b_1 = local_t2p_l922_ec6882db8b_1._value if not local_t2p_l922_ec6882db8b_1._state else local_t2p_l922_ec6882db8b_1.get()
        local_t2p_l923_8eaca52f49_2 = local_t2p_l923_8eaca52f49_2._value if not local_t2p_l923_8eaca52f49_2._state else local_t2p_l923_8eaca52f49_2.get()
        local_t2p_l924_90476d8159_3 = local_t2p_l924_90476d8159_3._value if not local_t2p_l924_90476d8159_3._state else local_t2p_l924_90476d8159_3.get()
        local_t2p_l925_62f5dd8f2e_4 = local_t2p_l925_62f5dd8f2e_4._value if not local_t2p_l925_62f5dd8f2e_4._state else local_t2p_l925_62f5dd8f2e_4.get()
        local_t2p_l926_b296909323_5 = local_t2p_l926_b296909323_5._value if not local_t2p_l926_b296909323_5._state else local_t2p_l926_b296909323_5.get()
        local_t2p_l928_9ea648a8e3_7 = local_t2p_l928_9ea648a8e3_7._value if not local_t2p_l928_9ea648a8e3_7._state else local_t2p_l928_9ea648a8e3_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a, unit_065c0f55de4e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a = True
    try:
        value_9 = local_t2p_l921_7b8cf40a5a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l922_ec6882db8b_1
        value_12 = local_t2p_l923_8eaca52f49_2
        value_13 = local_t2p_l924_90476d8159_3
        value_14 = local_t2p_l928_9ea648a8e3_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l925_62f5dd8f2e_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l926_b296909323_5
        value_19 = _Cell(value_18)
        value_20 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4(state, local_t2p_l939_cbe7f05893_0, local_t2p_l940_d44095e315_1, local_t2p_l941_c4eb588b19_2, local_t2p_l942_ac09700e8a_3, local_t2p_l943_4bfd2f2df0_4, local_t2p_l944_216d3a158f_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4"
    if not _by_value:
        local_t2p_l939_cbe7f05893_0 = local_t2p_l939_cbe7f05893_0._value if not local_t2p_l939_cbe7f05893_0._state else local_t2p_l939_cbe7f05893_0.get()
        local_t2p_l940_d44095e315_1 = local_t2p_l940_d44095e315_1._value if not local_t2p_l940_d44095e315_1._state else local_t2p_l940_d44095e315_1.get()
        local_t2p_l941_c4eb588b19_2 = local_t2p_l941_c4eb588b19_2._value if not local_t2p_l941_c4eb588b19_2._state else local_t2p_l941_c4eb588b19_2.get()
        local_t2p_l942_ac09700e8a_3 = local_t2p_l942_ac09700e8a_3._value if not local_t2p_l942_ac09700e8a_3._state else local_t2p_l942_ac09700e8a_3.get()
        local_t2p_l944_216d3a158f_5 = local_t2p_l944_216d3a158f_5._value if not local_t2p_l944_216d3a158f_5._state else local_t2p_l944_216d3a158f_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4, unit_51fda80c043a, unit_7d0fb497d195
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4 = True
    try:
        value_7 = local_t2p_l939_cbe7f05893_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l940_d44095e315_1
        value_10 = local_t2p_l944_216d3a158f_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l941_c4eb588b19_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l942_ac09700e8a_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l944_216d3a158f_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541(state, local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541"
    if not _by_value:
        local_t2p_l1007_cf393ce8a8_0 = local_t2p_l1007_cf393ce8a8_0._value if not local_t2p_l1007_cf393ce8a8_0._state else local_t2p_l1007_cf393ce8a8_0.get()
        local_t2p_l1008_bf0a245b94_1 = local_t2p_l1008_bf0a245b94_1._value if not local_t2p_l1008_bf0a245b94_1._state else local_t2p_l1008_bf0a245b94_1.get()
        local_t2p_l1009_59750beb02_2 = local_t2p_l1009_59750beb02_2._value if not local_t2p_l1009_59750beb02_2._state else local_t2p_l1009_59750beb02_2.get()
        local_t2p_l1010_9d06159309_3 = local_t2p_l1010_9d06159309_3._value if not local_t2p_l1010_9d06159309_3._state else local_t2p_l1010_9d06159309_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541 = True
    try:
        value_5 = local_t2p_l1010_9d06159309_3
        value_6 = local_t2p_l1010_9d06159309_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:21505:21515:parameterInput", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_7, True)
        value_9 = local_t2p_l1010_9d06159309_3
        value_10 = local_t2p_l1007_cf393ce8a8_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1008_bf0a245b94_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1009_59750beb02_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_16(value_18, value_20, value_22)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968), (state, capture0, capture1, capture2,))
        value_23 = value_16(value_11, value_13, value_15)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff(state, local_t2p_l1330_c9453930cf_0, local_t2p_l1331_4485f46601_1, local_t2p_l1332_d3a753b02b_2, local_t2p_l1333_9295fcca58_3, local_t2p_l1334_c303ee934b_4, local_t2p_l1335_3202cb875a_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff"
    if not _by_value:
        local_t2p_l1331_4485f46601_1 = local_t2p_l1331_4485f46601_1._value if not local_t2p_l1331_4485f46601_1._state else local_t2p_l1331_4485f46601_1.get()
        local_t2p_l1332_d3a753b02b_2 = local_t2p_l1332_d3a753b02b_2._value if not local_t2p_l1332_d3a753b02b_2._state else local_t2p_l1332_d3a753b02b_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_26306__b4527dcdff = True
    try:
        value_7 = local_t2p_l1331_4485f46601_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "_runner", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "epoch", True)
        value_10 = local_t2p_l1332_d3a753b02b_2
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l1331_4485f46601_1
            local_t2p_l1336_2c2947d66e_16 = value_16
            value_18 = "inertia"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            local_t2p_l1337_2c99b6794c_19 = value_19
            value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            local_t2p_l1338_7ba322e636_21 = value_21
            value_23 = local_t2p_l1336_2c2947d66e_16
            value_24 = local_t2p_l1337_2c99b6794c_19
            value_25 = local_t2p_l1338_7ba322e636_21
            value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_23, value_24, value_25, True, True)
            value_27 = local_t2p_l1338_7ba322e636_21
            value_28 = value_27
            value_29 = value_28
        else:
            value_30 = local_t2p_l1331_4485f46601_1
            local_t2p_l1339_d829d05837_30 = value_30
            value_32 = "inertia"
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            local_t2p_l1340_856eb1152f_33 = value_33
            value_35 = local_t2p_l1331_4485f46601_1
            local_t2p_l1341_bd7abc058d_35 = value_35
            value_37 = local_t2p_l1341_bd7abc058d_35
            value_38 = "_unload"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
            local_t2p_l1342_ce08cb95c6_40 = value_40
            value_42 = local_t2p_l1341_bd7abc058d_35
            value_43 = local_t2p_l1342_ce08cb95c6_40
            value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
            local_t2p_l1343_5f626a2bcc_44 = value_44
            value_46 = local_t2p_l1343_5f626a2bcc_44
            value_47 = local_t2p_l1341_bd7abc058d_35
            value_48 = local_t2p_l1342_ce08cb95c6_40
            value_49 = _Vector([], 0)
            local_t2p_l1344_a1f778db97_49 = _Cell(value_49)
            value_51 = local_t2p_l1344_a1f778db97_49
            value_52 = value_51
            value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_52, True)
            value_54 = value_53
            local_t2p_l1345_5857ac74f1_54 = value_54
            value_56 = local_t2p_l1339_d829d05837_30
            value_57 = local_t2p_l1340_856eb1152f_33
            value_58 = local_t2p_l1345_5857ac74f1_54
            value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_56, value_57, value_58, True, True)
            value_60 = local_t2p_l1345_5857ac74f1_54
            value_61 = value_60
            value_62 = value_61
            value_63 = 5.0
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
            return value_64
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_65
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e(state, local_t2p_l1371_3aa010e72e_0, local_t2p_l1372_b4130465be_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e"
    if not _by_value:
        local_t2p_l1371_3aa010e72e_0 = local_t2p_l1371_3aa010e72e_0._value if not local_t2p_l1371_3aa010e72e_0._state else local_t2p_l1371_3aa010e72e_0.get()
        local_t2p_l1372_b4130465be_1 = local_t2p_l1372_b4130465be_1._value if not local_t2p_l1372_b4130465be_1._state else local_t2p_l1372_b4130465be_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e = True
    try:
        value_3 = local_t2p_l1372_b4130465be_1
        value_4 = local_t2p_l1371_3aa010e72e_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_9d0614bfb3), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2(state, local_t2p_l1411_4909ad9f3c_0, local_t2p_l1412_ae748a23bd_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2"
    if not _by_value:
        local_t2p_l1411_4909ad9f3c_0 = local_t2p_l1411_4909ad9f3c_0._value if not local_t2p_l1411_4909ad9f3c_0._state else local_t2p_l1411_4909ad9f3c_0.get()
        local_t2p_l1412_ae748a23bd_1 = local_t2p_l1412_ae748a23bd_1._value if not local_t2p_l1412_ae748a23bd_1._state else local_t2p_l1412_ae748a23bd_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2, unit_2f3b6f3333d2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2 = True
    try:
        value_3 = local_t2p_l1412_ae748a23bd_1
        value_4 = local_t2p_l1411_4909ad9f3c_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8(state, local_t2p_l1521_01997123cb_0, local_t2p_l1522_212f692a1a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8"
    if not _by_value:
        local_t2p_l1521_01997123cb_0 = local_t2p_l1521_01997123cb_0._value if not local_t2p_l1521_01997123cb_0._state else local_t2p_l1521_01997123cb_0.get()
        local_t2p_l1522_212f692a1a_1 = local_t2p_l1522_212f692a1a_1._value if not local_t2p_l1522_212f692a1a_1._state else local_t2p_l1522_212f692a1a_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8 = True
    try:
        value_3 = local_t2p_l1522_212f692a1a_1
        value_4 = local_t2p_l1522_212f692a1a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "impl_27854", value_5, True)
        value_7 = local_t2p_l1522_212f692a1a_1
        value_8 = local_t2p_l1521_01997123cb_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_cffeecbae1), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238(state, local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238"
    if not _by_value:
        local_t2p_l1586_768e866e13_0 = local_t2p_l1586_768e866e13_0._value if not local_t2p_l1586_768e866e13_0._state else local_t2p_l1586_768e866e13_0.get()
        local_t2p_l1587_003c71ccc2_1 = local_t2p_l1587_003c71ccc2_1._value if not local_t2p_l1587_003c71ccc2_1._state else local_t2p_l1587_003c71ccc2_1.get()
        local_t2p_l1588_00f54d98b5_2 = local_t2p_l1588_00f54d98b5_2._value if not local_t2p_l1588_00f54d98b5_2._state else local_t2p_l1588_00f54d98b5_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_cb6cd422308a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238 = True
    try:
        value_4 = local_t2p_l1588_00f54d98b5_2
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l1589_cb5f17c588_5 = value_5
        value_7 = local_t2p_l1589_cb5f17c588_5
        value_8 = "resolve"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l1590_bf43ab69f7_10 = value_10
        value_12 = local_t2p_l1589_cb5f17c588_5
        value_13 = local_t2p_l1590_bf43ab69f7_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l1591_6a01b3a610_14 = value_14
        value_16 = local_t2p_l1591_6a01b3a610_14
        value_17 = local_t2p_l1589_cb5f17c588_5
        value_18 = local_t2p_l1590_bf43ab69f7_10
        value_19 = _Vector([], 0)
        local_t2p_l1592_e56ce52d78_19 = _Cell(value_19)
        value_21 = local_t2p_l1592_e56ce52d78_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_24, True)
        value_26 = local_t2p_l1588_00f54d98b5_2
        value_27 = local_t2p_l1586_768e866e13_0
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l1587_003c71ccc2_1
        value_30 = _Cell(value_29)
        def value_31(capture0, capture1):
            def invoke(argument2):
                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                value_34 = capture1._value if not capture1._state else capture1.get()
                value_35 = _Cell(value_34)
                return value_31(value_33, value_35)
            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_275_d82e35b882), (state, capture0, capture1,))
        value_36 = value_31(value_28, value_30)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b(state, local_t2p_l1739_18e2cbe73b_0, local_t2p_l1740_c799d710c8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b"
    if not _by_value:
        local_t2p_l1740_c799d710c8_1 = local_t2p_l1740_c799d710c8_1._value if not local_t2p_l1740_c799d710c8_1._state else local_t2p_l1740_c799d710c8_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_56e67f7c5b = True
    try:
        value_3 = local_t2p_l1740_c799d710c8_1
        value_4 = local_t2p_l1740_c799d710c8_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece(state, local_t2p_l1743_be3afb5a83_0, local_t2p_l1744_8831f91762_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece"
    if not _by_value:
        local_t2p_l1743_be3afb5a83_0 = local_t2p_l1743_be3afb5a83_0._value if not local_t2p_l1743_be3afb5a83_0._state else local_t2p_l1743_be3afb5a83_0.get()
        local_t2p_l1744_8831f91762_1 = local_t2p_l1744_8831f91762_1._value if not local_t2p_l1744_8831f91762_1._state else local_t2p_l1744_8831f91762_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece, unit_2f3b6f3333d2, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_eac0699ece = True
    try:
        value_3 = local_t2p_l1744_8831f91762_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1744_8831f91762_1
            value_7 = local_t2p_l1743_be3afb5a83_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_285_df96e48b74), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1744_8831f91762_1
            value_15 = local_t2p_l1743_be3afb5a83_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65(state, local_t2p_l1806_b3808705ac_0, local_t2p_l1807_3763327257_1, local_t2p_l1808_8d3b704df6_2, local_t2p_l1809_c7c1522d57_3, local_t2p_l1810_149d83d473_4, local_t2p_l1811_fc8bc43709_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65"
    if not _by_value:
        local_t2p_l1807_3763327257_1 = local_t2p_l1807_3763327257_1._value if not local_t2p_l1807_3763327257_1._state else local_t2p_l1807_3763327257_1.get()
        local_t2p_l1808_8d3b704df6_2 = local_t2p_l1808_8d3b704df6_2._value if not local_t2p_l1808_8d3b704df6_2._state else local_t2p_l1808_8d3b704df6_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65 = True
    try:
        value_7 = True
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
        local_t2p_l1812_08ddfd15f3_8 = value_8
        value_10 = local_t2p_l1808_8d3b704df6_2
        value_11 = local_t2p_l1812_08ddfd15f3_8
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_10, value_11, True)
        value_13 = local_t2p_l1812_08ddfd15f3_8
        value_14 = value_13
        value_15 = value_14
        value_16 = local_t2p_l1807_3763327257_1
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        local_t2p_l1813_869e7240c7_17 = value_17
        value_19 = local_t2p_l1813_869e7240c7_17
        value_20 = "restart"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l1814_a6b4e07565_22 = value_22
        value_24 = local_t2p_l1813_869e7240c7_17
        value_25 = local_t2p_l1814_a6b4e07565_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l1815_54b1aa7ace_26 = value_26
        value_28 = local_t2p_l1815_54b1aa7ace_26
        value_29 = local_t2p_l1813_869e7240c7_17
        value_30 = local_t2p_l1814_a6b4e07565_22
        value_31 = _Vector([], 0)
        local_t2p_l1816_4de8ee08d1_31 = _Cell(value_31)
        value_33 = local_t2p_l1816_4de8ee08d1_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_34, True)
        value_36 = value_35
        return value_36
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_37
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_fiber_ts_t2p_call_3004_87444eae45(state, local_t2p_l1817_f1d8fe27b6_0, local_t2p_l1818_e739cb0fcb_1, local_t2p_l1819_a9f6c5765b_2, local_t2p_l1820_ade621eb4f_3, local_t2p_l1821_0790a6e4dc_4, local_t2p_l1822_f71eb15f2a_5, local_t2p_l1823_5641d3b67c_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_3004_87444eae45"
    if not _by_value:
        local_t2p_l1817_f1d8fe27b6_0 = local_t2p_l1817_f1d8fe27b6_0._value if not local_t2p_l1817_f1d8fe27b6_0._state else local_t2p_l1817_f1d8fe27b6_0.get()
        local_t2p_l1818_e739cb0fcb_1 = local_t2p_l1818_e739cb0fcb_1._value if not local_t2p_l1818_e739cb0fcb_1._state else local_t2p_l1818_e739cb0fcb_1.get()
        local_t2p_l1819_a9f6c5765b_2 = local_t2p_l1819_a9f6c5765b_2._value if not local_t2p_l1819_a9f6c5765b_2._state else local_t2p_l1819_a9f6c5765b_2.get()
        local_t2p_l1820_ade621eb4f_3 = local_t2p_l1820_ade621eb4f_3._value if not local_t2p_l1820_ade621eb4f_3._state else local_t2p_l1820_ade621eb4f_3.get()
        local_t2p_l1821_0790a6e4dc_4 = local_t2p_l1821_0790a6e4dc_4._value if not local_t2p_l1821_0790a6e4dc_4._state else local_t2p_l1821_0790a6e4dc_4.get()
        local_t2p_l1823_5641d3b67c_6 = local_t2p_l1823_5641d3b67c_6._value if not local_t2p_l1823_5641d3b67c_6._state else local_t2p_l1823_5641d3b67c_6.get()
    try:
        value_8 = local_t2p_l1817_f1d8fe27b6_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1818_e739cb0fcb_1
        value_11 = local_t2p_l1819_a9f6c5765b_2
        value_12 = local_t2p_l1823_5641d3b67c_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1820_ade621eb4f_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1821_0790a6e4dc_4
        value_17 = _Cell(value_16)
        value_18 = fn_vendor_cordis_src_fiber_ts_t2p_fn_30042__280ac1fd65(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef(state, local_t2p_l1838_93c4bf17fb_0, local_t2p_l1839_d5e07013e0_1, local_t2p_l1840_519ddbc968_2, local_t2p_l1841_37671b7c6f_3, local_t2p_l1842_ea6b8f385e_4, local_t2p_l1843_a2928fea3d_5, local_t2p_l1844_94b0f3c920_6, local_t2p_l1845_fb27d92f6e_7, local_t2p_l1846_c34a4e86d0_8, local_t2p_l1847_695a0eb042_9, local_t2p_l1848_9e43fe2c72_10, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef"
    if not _by_value:
        local_t2p_l1838_93c4bf17fb_0 = local_t2p_l1838_93c4bf17fb_0._value if not local_t2p_l1838_93c4bf17fb_0._state else local_t2p_l1838_93c4bf17fb_0.get()
        local_t2p_l1839_d5e07013e0_1 = local_t2p_l1839_d5e07013e0_1._value if not local_t2p_l1839_d5e07013e0_1._state else local_t2p_l1839_d5e07013e0_1.get()
        local_t2p_l1840_519ddbc968_2 = local_t2p_l1840_519ddbc968_2._value if not local_t2p_l1840_519ddbc968_2._state else local_t2p_l1840_519ddbc968_2.get()
        local_t2p_l1841_37671b7c6f_3 = local_t2p_l1841_37671b7c6f_3._value if not local_t2p_l1841_37671b7c6f_3._state else local_t2p_l1841_37671b7c6f_3.get()
        local_t2p_l1842_ea6b8f385e_4 = local_t2p_l1842_ea6b8f385e_4._value if not local_t2p_l1842_ea6b8f385e_4._state else local_t2p_l1842_ea6b8f385e_4.get()
        local_t2p_l1843_a2928fea3d_5 = local_t2p_l1843_a2928fea3d_5._value if not local_t2p_l1843_a2928fea3d_5._state else local_t2p_l1843_a2928fea3d_5.get()
        local_t2p_l1844_94b0f3c920_6 = local_t2p_l1844_94b0f3c920_6._value if not local_t2p_l1844_94b0f3c920_6._state else local_t2p_l1844_94b0f3c920_6.get()
        local_t2p_l1845_fb27d92f6e_7 = local_t2p_l1845_fb27d92f6e_7._value if not local_t2p_l1845_fb27d92f6e_7._state else local_t2p_l1845_fb27d92f6e_7.get()
        local_t2p_l1846_c34a4e86d0_8 = local_t2p_l1846_c34a4e86d0_8._value if not local_t2p_l1846_c34a4e86d0_8._state else local_t2p_l1846_c34a4e86d0_8.get()
        local_t2p_l1848_9e43fe2c72_10 = local_t2p_l1848_9e43fe2c72_10._value if not local_t2p_l1848_9e43fe2c72_10._state else local_t2p_l1848_9e43fe2c72_10.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef = True
    try:
        value_12 = local_t2p_l1838_93c4bf17fb_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1839_d5e07013e0_1
        value_15 = local_t2p_l1840_519ddbc968_2
        value_16 = local_t2p_l1841_37671b7c6f_3
        value_17 = local_t2p_l1842_ea6b8f385e_4
        value_18 = local_t2p_l1843_a2928fea3d_5
        value_19 = local_t2p_l1844_94b0f3c920_6
        value_20 = local_t2p_l1848_9e43fe2c72_10
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l1845_fb27d92f6e_7
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l1846_c34a4e86d0_8
        value_25 = _Cell(value_24)
        value_26 = unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_fn_30128__b26d0a758a(state, value_13, value_14, value_15, value_16, value_17, value_18, value_19, value_21, value_23, value_25, True)
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27(state, local_t2p_l1853_8f5ffdd6e7_0, local_t2p_l1854_9627dafb4c_1, local_t2p_l1855_109a78123b_2, local_t2p_l1856_7b4f91d086_3, local_t2p_l1857_e754516cbe_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27"
    if not _by_value:
        local_t2p_l1853_8f5ffdd6e7_0 = local_t2p_l1853_8f5ffdd6e7_0._value if not local_t2p_l1853_8f5ffdd6e7_0._state else local_t2p_l1853_8f5ffdd6e7_0.get()
        local_t2p_l1854_9627dafb4c_1 = local_t2p_l1854_9627dafb4c_1._value if not local_t2p_l1854_9627dafb4c_1._state else local_t2p_l1854_9627dafb4c_1.get()
        local_t2p_l1855_109a78123b_2 = local_t2p_l1855_109a78123b_2._value if not local_t2p_l1855_109a78123b_2._state else local_t2p_l1855_109a78123b_2.get()
        local_t2p_l1857_e754516cbe_4 = local_t2p_l1857_e754516cbe_4._value if not local_t2p_l1857_e754516cbe_4._state else local_t2p_l1857_e754516cbe_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27 = True
    try:
        value_6 = local_t2p_l1853_8f5ffdd6e7_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1857_e754516cbe_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1854_9627dafb4c_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1855_109a78123b_2
        value_13 = _Cell(value_12)
        value_14 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_fn_30901__81b2a7cb34(state, value_7, value_9, value_11, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb(state, local_t2p_l1972_777f13de07_0, local_t2p_l1973_2f094d1985_1, local_t2p_l1974_d7cbbe605a_2, local_t2p_l1975_bfdb10d27a_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb"
    if not _by_value:
        local_t2p_l1975_bfdb10d27a_3 = local_t2p_l1975_bfdb10d27a_3._value if not local_t2p_l1975_bfdb10d27a_3._state else local_t2p_l1975_bfdb10d27a_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_412a22acdb = True
    try:
        value_5 = local_t2p_l1975_bfdb10d27a_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487(state, local_t2p_l2029_00806345f5_0, local_t2p_l2030_58e210c312_1, local_t2p_l2031_33834f0902_2, local_t2p_l2032_92ed1c5f80_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487"
    if not _by_value:
        local_t2p_l2029_00806345f5_0 = local_t2p_l2029_00806345f5_0._value if not local_t2p_l2029_00806345f5_0._state else local_t2p_l2029_00806345f5_0.get()
        local_t2p_l2030_58e210c312_1 = local_t2p_l2030_58e210c312_1._value if not local_t2p_l2030_58e210c312_1._state else local_t2p_l2030_58e210c312_1.get()
        local_t2p_l2031_33834f0902_2 = local_t2p_l2031_33834f0902_2._value if not local_t2p_l2031_33834f0902_2._state else local_t2p_l2031_33834f0902_2.get()
        local_t2p_l2032_92ed1c5f80_3 = local_t2p_l2032_92ed1c5f80_3._value if not local_t2p_l2032_92ed1c5f80_3._state else local_t2p_l2032_92ed1c5f80_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487 = True
    try:
        value_5 = local_t2p_l2032_92ed1c5f80_3
        value_6 = local_t2p_l2029_00806345f5_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l2030_58e210c312_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2031_33834f0902_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                value_19 = capture2._value if not capture2._state else capture2.get()
                value_20 = _Cell(value_19)
                return value_12(value_15, value_18, value_20)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b), (state, capture0, capture1, capture2,))
        value_21 = value_12(value_7, value_9, value_11)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_21, True)
        return None
    except _Return as returned:
        return returned.value
