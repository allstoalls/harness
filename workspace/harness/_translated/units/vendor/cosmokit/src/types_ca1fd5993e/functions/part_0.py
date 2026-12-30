# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c = False
def fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c"
    if not _by_value:
        local_t2p_l21_5df930dc86_3 = local_t2p_l21_5df930dc86_3._value if not local_t2p_l21_5df930dc86_3._state else local_t2p_l21_5df930dc86_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c, unit_5f3557233179, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:312", "is", 2.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = "ArrayBuffer"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l21_5df930dc86_3
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l22_ac72df1520_14 = _Cell(value_14)
        value_16 = local_t2p_l22_ac72df1520_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_17, "is", True, True)
        local_t2p_l23_70c7383ef8_18 = value_18
        value_20 = local_t2p_l23_70c7383ef8_18
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_23 = local_t2p_l23_70c7383ef8_18
            value_22 = value_23
        else:
            def value_24():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_24()
                return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
            value_25 = value_24()
            value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:312", "is", 2.0, "", True, True, value_25, True)
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_28 = "SharedArrayBuffer"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = _Cell(value_29)
            value_31 = local_t2p_l21_5df930dc86_3
            value_32 = _Cell(value_31)
            value_33 = _Vector([value_30, value_32], 2)
            local_t2p_l24_80c640f929_33 = _Cell(value_33)
            value_35 = local_t2p_l24_80c640f929_33
            value_36 = value_35
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_26, value_27, value_36, "is", True, True)
            value_22 = value_37
        value_38 = value_22
        return value_38
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771"
    if not _by_value:
        local_t2p_l158_d72a5b5a82_0 = local_t2p_l158_d72a5b5a82_0._value if not local_t2p_l158_d72a5b5a82_0._state else local_t2p_l158_d72a5b5a82_0.get()
        local_t2p_l159_6525af1b89_1 = local_t2p_l159_6525af1b89_1._value if not local_t2p_l159_6525af1b89_1._state else local_t2p_l159_6525af1b89_1.get()
        local_t2p_l161_56399994a4_3 = local_t2p_l161_56399994a4_3._value if not local_t2p_l161_56399994a4_3._state else local_t2p_l161_56399994a4_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771 = True
    try:
        value_5 = local_t2p_l159_6525af1b89_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l161_56399994a4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l158_d72a5b5a82_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l161_56399994a4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20(state, local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2, local_t2p_l353_e7ab0aad91_3, local_t2p_l354_3cc7795cc5_4, local_t2p_l355_f589554cb5_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20"
    if not _by_value:
        local_t2p_l350_8dda48208b_0 = local_t2p_l350_8dda48208b_0._value if not local_t2p_l350_8dda48208b_0._state else local_t2p_l350_8dda48208b_0.get()
        local_t2p_l351_b2d5fd1391_1 = local_t2p_l351_b2d5fd1391_1._value if not local_t2p_l351_b2d5fd1391_1._state else local_t2p_l351_b2d5fd1391_1.get()
        local_t2p_l352_a99d0414e6_2 = local_t2p_l352_a99d0414e6_2._value if not local_t2p_l352_a99d0414e6_2._state else local_t2p_l352_a99d0414e6_2.get()
        local_t2p_l353_e7ab0aad91_3 = local_t2p_l353_e7ab0aad91_3._value if not local_t2p_l353_e7ab0aad91_3._state else local_t2p_l353_e7ab0aad91_3.get()
        local_t2p_l355_f589554cb5_5 = local_t2p_l355_f589554cb5_5._value if not local_t2p_l355_f589554cb5_5._state else local_t2p_l355_f589554cb5_5.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20, unit_51fda80c043a, unit_613f6f1db720
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_a as unit_613f6f1db720
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20 = True
    try:
        value_7 = local_t2p_l350_8dda48208b_0
        value_8 = local_t2p_l351_b2d5fd1391_1
        value_9 = local_t2p_l355_f589554cb5_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l352_a99d0414e6_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l353_e7ab0aad91_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l355_f589554cb5_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l355_f589554cb5_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_fn_4284_3e4e335443(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_types_ts_base64ToArr_d3099c0403
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_types_ts_arrayBuffer_b4ee1204e4
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
