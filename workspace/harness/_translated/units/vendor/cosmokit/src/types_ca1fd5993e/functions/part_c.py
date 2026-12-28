# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87 = False
def fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87"
    global _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0e25d4f9ffb, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_0 as unit_a0e25d4f9ffb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cosmokit_src_types_ts_isArrayBuff_82da4b9c87 = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("vendor_cosmokit_src_types_ts:974")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("isArrayBufferLike")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(1.0)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(True)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(True)
                        _stmt_stack[-1].append(value_10)
                        def value_11():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_11()
                            return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_3ebdab37b0(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        with _roots.heap.scope_context:
                            try:
                                value_18 = local_t2p_l28_fa5f01525c_3.get()
                                value_19 = _Cell(value_18)
                                value_20 = _Vector([value_19], 1)
                                local_t2p_l29_4c5d1997b2_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l29_4c5d1997b2_20)
                            value_23 = value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("isArrayBufferLike")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_15, value_17, value_24, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l30_f4b3324412_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l30_f4b3324412_27)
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
                    value_29 = local_t2p_l30_f4b3324412_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_30)
                    if value_31:
                        value_33 = local_t2p_l30_f4b3324412_27
                        value_32 = value_33
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_34 = _Cell("ArrayBuffer")
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(True)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_34, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l31_c45a39a612_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_36)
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
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l31_c45a39a612_36
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = "isView"
                                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_40,))
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_39, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l32_adacdc6612_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_43)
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
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l31_c45a39a612_36
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l32_adacdc6612_43
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_46, value_48)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l33_2273933e52_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l33_2273933e52_49)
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
                            value_51 = local_t2p_l33_2273933e52_49
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l31_c45a39a612_36
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l32_adacdc6612_43
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            with _roots.heap.scope_context:
                                try:
                                    value_57 = local_t2p_l28_fa5f01525c_3.get()
                                    value_58 = _Cell(value_57)
                                    value_59 = _Vector([value_58], 1)
                                    local_t2p_l34_ff37ecc8ca_59 = _roots.bind(_Cell(value_59))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = _roots.keep(local_t2p_l34_ff37ecc8ca_59)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_52, value_54, value_56, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = value_64
                        value_32 = value_65
                    value_66 = _roots.keep(value_32)
                _roots.operands[0].append(value_66)
                return value_66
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746, unit_613f6f1db720, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_a as unit_613f6f1db720
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746 = True
    with state._heap.frame(state, (local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l424_7b20a309d4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l421_8683cd7679_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l422_e0d8907585_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l424_7b20a309d4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l424_7b20a309d4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_fn_6348_ebdd4c6ce6(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d, unit_5f3557233179, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d = True
    with state._heap.frame(state, (local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l457_5c93c63624_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l454_5c168e2a85_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l455_0676711305_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l457_5c93c63624_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_fn_6779_4e803f487c(state, value_6, value_8, value_10, value_15)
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
