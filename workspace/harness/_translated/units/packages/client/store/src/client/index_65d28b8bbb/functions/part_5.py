# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_src_client_index_t_101c360245 = False
def fn_packages_client_store_src_client_index_t_101c360245(state):
    "Generated function: fn_packages_client_store_src_client_index_t_101c360245"
    global _linked_fn_packages_client_store_src_client_index_t_101c360245, unit_3c42c83b68ad
    if not _linked_fn_packages_client_store_src_client_index_t_101c360245:
        from pcc_npm_immer.units.dist import immer_5af9cbcc5a as unit_3c42c83b68ad
        _linked_fn_packages_client_store_src_client_index_t_101c360245 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_______npm_catalog_evidence_20261017_cach_e7708c86d2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_store_src_client_index_t_43f79583f1 = False
def fn_packages_client_store_src_client_index_t_43f79583f1(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3, local_t2p_l333_c4a0bbdee7_4, local_t2p_l334_b526001ead_5):
    "Generated function: fn_packages_client_store_src_client_index_t_43f79583f1"
    global _linked_fn_packages_client_store_src_client_index_t_43f79583f1, unit_b16255e76262
    if not _linked_fn_packages_client_store_src_client_index_t_43f79583f1:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_8 as unit_b16255e76262
        _linked_fn_packages_client_store_src_client_index_t_43f79583f1 = True
    with state._heap.frame(state, (local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3, local_t2p_l333_c4a0bbdee7_4, local_t2p_l334_b526001ead_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l329_66e44cccec_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l330_a7a556d2e6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l334_b526001ead_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l331_04a0b96ad3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l332_2e8e5cea2c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_b16255e76262.fn_packages_client_store_src_client_index_t_9e90d889ce(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn_packages_client_store_src_client_index_t_57b5ac3988 = False
def fn_packages_client_store_src_client_index_t_57b5ac3988(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3):
    "Generated function: fn_packages_client_store_src_client_index_t_57b5ac3988"
    global _linked_fn_packages_client_store_src_client_index_t_57b5ac3988, unit_3d0c4d3b503e, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_src_client_index_t_57b5ac3988:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_src_client_index_t_57b5ac3988 = True
    with state._heap.frame(state, (local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l505_c54c4e8bce_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("undefined")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(True)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_8, value_12)
                        value_14 = value_13
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l509_30ff9f5cf5_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_15)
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
                    value_17 = local_t2p_l509_30ff9f5cf5_15
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l509_30ff9f5cf5_15
                        value_20 = value_21
                    else:
                        value_22 = _Cell("localStorage")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_22, value_23)
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "undefined"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_27, value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_20 = value_33
                    value_34 = _roots.keep(value_20)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_35)
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_37)
                        raise _Return(value_37)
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
                else:
                    pass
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
                value_38 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_40 = _Cell("localStorage")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(True)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_40, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l510_f728cb540b_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l510_f728cb540b_42)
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
                                    value_44 = local_t2p_l510_f728cb540b_42
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = "removeItem"
                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_46,))
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_45, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l511_fda375da5f_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l511_fda375da5f_49)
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
                                    value_51 = local_t2p_l510_f728cb540b_42
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l511_fda375da5f_49
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_52, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    local_t2p_l512_06d1e42187_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l512_06d1e42187_55)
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
                                value_57 = local_t2p_l512_06d1e42187_55
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l510_f728cb540b_42
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l511_fda375da5f_49
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_63 = local_t2p_l505_c54c4e8bce_0.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _roots.keep(_Vector([value_66], 1))
                                        local_t2p_l513_e75f8ec5d5_67 = _roots.bind(_Cell(value_67))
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
                                    value_69 = _roots.keep(local_t2p_l513_e75f8ec5d5_67)
                                    value_70 = value_69
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_58, value_60, value_62, value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = value_72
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
                    except _Thrown as value_39:
                        if value_39.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l514_a1b60fd3d9_73 = _roots.bind(_Cell(value_39.value))
                        else:
                            raise
                except BaseException as value_39:
                    value_38 = value_39
                if not isinstance(value_38, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_38):
                            pass
                    except BaseException as value_39:
                        value_38 = value_39
                if value_38 is not None:
                    raise value_38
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
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_75)
                raise _Return(value_75)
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
