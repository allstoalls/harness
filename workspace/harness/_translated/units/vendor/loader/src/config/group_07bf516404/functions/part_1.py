# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_99f2f0f4e0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef = False
def fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef, unit_a28d0c353178, unit_d9c6204afeab
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_f as unit_d9c6204afeab
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l31_c45a39a612_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l31_c45a39a612_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3, invoke, clone, state._function_code(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_22643734a3), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_8181145357 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_8181145357(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_8181145357"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8181145357, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8181145357:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_8181145357 = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l33_2273933e52_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l33_2273933e52_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("entry_1118")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l34_ff37ecc8ca_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_8)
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
                        value_10 = local_t2p_l34_ff37ecc8ca_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "update"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l35_b2aa569bbd_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_15)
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
                        value_17 = local_t2p_l34_ff37ecc8ca_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l35_b2aa569bbd_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l36_817f2a98e4_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_21)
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
                    value_23 = local_t2p_l36_817f2a98e4_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l34_ff37ecc8ca_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l35_b2aa569bbd_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l33_2273933e52_1.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("options_894")
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_30, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = True
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = True
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_33, value_36, value_39], 3))
                            local_t2p_l37_91a9f6584d_40 = _roots.bind(_Cell(value_40))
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
                        value_42 = _roots.keep(local_t2p_l37_91a9f6584d_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_47)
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
                value_49 = local_t2p_l33_2273933e52_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                def value_53(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef(state, capture0, _Cell(argument1))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _Cell(value_54)
                        return value_53(value_55)
                    return _Function(fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef, invoke, clone, state._function_code(fn_vendor_loader_src_config_group_ts_t2p_as_73a29c5eef), (state, capture0,))
                value_56 = _roots.keep(value_53(value_52))
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_57)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073, unit_55be0e491afa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_2 as unit_55be0e491afa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073 = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l73_0c46b7f83c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("issues_941")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l73_0c46b7f83c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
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
                value_11 = local_t2p_l73_0c46b7f83c_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c, invoke, clone, state._function_code(unit_55be0e491afa.fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0, unit_a28d0c353178, unit_cb71145493b5
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_3 as unit_cb71145493b5
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0 = True
    with state._heap.frame(state, (local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l203_4e0e49947a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l203_4e0e49947a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l202_29620d5fd4_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274, invoke, clone, state._function_code(unit_cb71145493b5.fn_vendor_loader_src_config_group_ts_t2p_as_74c2f1a274), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea = False
def fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea = True
    with state._heap.frame(state, (local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l207_f203ca8f52_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61(state, local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61, unit_22183e80031a, unit_4d89f1d7a209, unit_8996efbea591, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f5453ebb61 = True
    with state._heap.frame(state, (local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l343_a5205c3b57_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Object")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l344_14dfc5db96_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l344_14dfc5db96_7)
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
                        value_9 = local_t2p_l344_14dfc5db96_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "fromEntries"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l345_3f7dd99a61_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_14)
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
                        value_16 = local_t2p_l344_14dfc5db96_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l345_3f7dd99a61_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l346_6915abd1f2_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_20)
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
                    value_22 = local_t2p_l346_6915abd1f2_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l344_14dfc5db96_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l345_3f7dd99a61_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l343_a5205c3b57_1.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("oldConfig_3220")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l347_8684e3be51_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l347_8684e3be51_31)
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
                                    value_33 = local_t2p_l347_8684e3be51_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = "map"
                                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l348_5ae7dcd2e8_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l348_5ae7dcd2e8_38)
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
                                    value_40 = local_t2p_l347_8684e3be51_31
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l348_5ae7dcd2e8_38
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l349_5e2d6d5316_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l349_5e2d6d5316_44)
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
                                value_46 = local_t2p_l349_5e2d6d5316_44
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l347_8684e3be51_31
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l348_5ae7dcd2e8_38
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = _Cell("")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell("")
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(False)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(True)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l342_b343c6b969_0.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        def value_59(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_60 = capture0.get()
                                                value_61 = _Cell(value_60)
                                                return value_59(value_61)
                                            return _Function(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d, invoke, clone, state._function_code(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_ca_22960ce32d), (state, capture0,))
                                        value_62 = _roots.keep(value_59(value_58))
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_52, value_53, value_54, value_55, value_56, value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _roots.keep(_Vector([value_65], 1))
                                        local_t2p_l350_8dda48208b_66 = _roots.bind(_Cell(value_66))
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
                                    value_68 = _roots.keep(local_t2p_l350_8dda48208b_66)
                                    value_69 = value_68
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = value_71
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _roots.keep(_Vector([value_73], 1))
                            local_t2p_l351_b2d5fd1391_74 = _roots.bind(_Cell(value_74))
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
                        value_76 = _roots.keep(local_t2p_l351_b2d5fd1391_74)
                        value_77 = value_76
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_81)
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
                value_83 = local_t2p_l343_a5205c3b57_1.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l342_b343c6b969_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87(capture0):
                    def invoke(argument1):
                        return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1(state, capture0, _Cell(argument1))
                    def clone():
                        value_88 = capture0.get()
                        value_89 = _Cell(value_88)
                        return value_87(value_89)
                    return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1), (state, capture0,))
                value_90 = _roots.keep(value_87(value_86))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_84, value_91)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7 = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7(state, local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7, unit_a08a743a62ea, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7 = True
    with state._heap.frame(state, (local_t2p_l431_a3c7a6ae7b_0, local_t2p_l432_a407c87dff_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l432_a407c87dff_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l431_a3c7a6ae7b_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_ge_0b3de27f1f), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299(state)
                    def clone():
                        return value_3()
                    return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8ef29bc299), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e(state)
                    def clone():
                        return value_6()
                    return _Function(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e, invoke, clone, state._function_code(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_mo_7bdce5100e), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae(state)
                    def clone():
                        return value_12()
                    return _Function(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae, invoke, clone, state._function_code(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_mo_496e4221ae), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca(state)
                    def clone():
                        return value_15()
                    return _Function(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca, invoke, clone, state._function_code(unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_mo_8e31d88aca), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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
                value_19 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/loader/src/config/group.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_2ddfd5d2d7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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
