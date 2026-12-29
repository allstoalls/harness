# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c = False
def fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c"
    global _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c, unit_5f3557233179, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c = True
    with state._heap.frame(state, (local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("vendor_cosmokit_src_types_ts:312")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("is")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(2.0)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(True)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(True)
                        _stmt_stack[-1].append(value_10)
                        def value_11():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_11()
                            return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_e64255e319(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        with _roots.heap.scope_context:
                            try:
                                value_18 = "ArrayBuffer"
                                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                                value_20 = _Cell(value_19)
                                value_21 = local_t2p_l21_5df930dc86_3.get()
                                value_22 = _Cell(value_21)
                                value_23 = _Vector([value_20, value_22], 2)
                                local_t2p_l22_ac72df1520_23 = _roots.bind(_Cell(value_23))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = _roots.keep(local_t2p_l22_ac72df1520_23)
                            value_26 = value_25
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("is")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_15, value_17, value_27, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l23_70c7383ef8_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l23_70c7383ef8_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_33)
                    if value_34:
                        value_36 = local_t2p_l23_70c7383ef8_30
                        value_35 = value_36
                    else:
                        value_37 = _Cell("vendor_cosmokit_src_types_ts:312")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("is")
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(2.0)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("")
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(True)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        def value_43():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_43()
                            return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                        value_44 = _roots.keep(value_43())
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_e64255e319(state, value_37, value_38, value_39, value_40, value_41, value_42, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        with _roots.heap.scope_context:
                            try:
                                value_50 = "SharedArrayBuffer"
                                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                value_52 = _Cell(value_51)
                                value_53 = local_t2p_l21_5df930dc86_3.get()
                                value_54 = _Cell(value_53)
                                value_55 = _Vector([value_52, value_54], 2)
                                local_t2p_l24_80c640f929_55 = _roots.bind(_Cell(value_55))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = _roots.keep(local_t2p_l24_80c640f929_55)
                            value_58 = value_57
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("is")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(True)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_47, value_49, value_59, value_60, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_35 = value_62
                    value_63 = _roots.keep(value_35)
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_64)
                return value_64
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, unit_4d89f1d7a209
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771 = True
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l159_6525af1b89_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l161_56399994a4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l158_d72a5b5a82_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l161_56399994a4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_vendor_cosmokit_src_types_ts_isArrayBuff_ab26625b4c(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20(state, local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2, local_t2p_l353_e7ab0aad91_3, local_t2p_l354_3cc7795cc5_4, local_t2p_l355_f589554cb5_5):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20, unit_4d89f1d7a209, unit_613f6f1db720
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_a as unit_613f6f1db720
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_42_f11a240b20 = True
    with state._heap.frame(state, (local_t2p_l350_8dda48208b_0, local_t2p_l351_b2d5fd1391_1, local_t2p_l352_a99d0414e6_2, local_t2p_l353_e7ab0aad91_3, local_t2p_l354_3cc7795cc5_4, local_t2p_l355_f589554cb5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l350_8dda48208b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l351_b2d5fd1391_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l355_f589554cb5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l352_a99d0414e6_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l353_e7ab0aad91_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l355_f589554cb5_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l355_f589554cb5_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_fn_4284_3e4e335443(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_types_ts_base64ToArr_d3099c0403.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_types_ts_arrayBuffer_b4ee1204e4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
