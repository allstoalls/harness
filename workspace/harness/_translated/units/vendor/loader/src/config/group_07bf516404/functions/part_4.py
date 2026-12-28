# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208, unit_5eff9a3dc39c
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_58b2148208 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190, unit_74c57addc6ff
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190:
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_0f41327190 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4a14625fb = False
def fn_vendor_loader_src_config_group_ts_t2p_as_e4a14625fb(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_e4a14625fb"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4a14625fb, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4a14625fb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4a14625fb = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l25_e68f9c066f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401, unit_22183e80031a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_00cfe03401 = True
    with state._heap.frame(state, (local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l82_620cd159b2_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l82_620cd159b2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:894:927:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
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
                value_11 = local_t2p_l82_620cd159b2_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l81_ac80d6242e_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8(state, local_t2p_l272_de3e04135b_0, local_t2p_l273_599ca134c8_1, local_t2p_l274_814c01004e_2, local_t2p_l275_13f950b6f8_3) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8, unit_201ee838ff6f, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a28f9254e8 = True
    with state._heap.frame(state, (local_t2p_l272_de3e04135b_0, local_t2p_l273_599ca134c8_1, local_t2p_l274_814c01004e_2, local_t2p_l275_13f950b6f8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l275_13f950b6f8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l275_13f950b6f8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:3659:3661:parameterInput")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_11)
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
                value_13 = local_t2p_l275_13f950b6f8_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l272_de3e04135b_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l273_599ca134c8_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l274_814c01004e_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_1aae260824799b(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_1d93aa0204), (state, capture0, capture1, capture2,))
                value_29 = _roots.keep(value_21(value_16, value_18, value_20))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_30)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9(state, local_t2p_l283_a60f7df81f_0, local_t2p_l284_dfa7d30a39_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9, unit_259fa5880ff7, unit_4d89f1d7a209, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_af0c78dd9a56, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_e as unit_af0c78dd9a56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_37d3a386a9 = True
    with state._heap.frame(state, (local_t2p_l283_a60f7df81f_0, local_t2p_l284_dfa7d30a39_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l284_dfa7d30a39_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Promise")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l285_2425caa580_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l285_2425caa580_7)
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
                        value_9 = local_t2p_l285_2425caa580_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "all"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l286_8dc26dbca8_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_14)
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
                        value_16 = local_t2p_l285_2425caa580_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l286_8dc26dbca8_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l287_01dde00aec_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l287_01dde00aec_20)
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
                    value_22 = local_t2p_l287_01dde00aec_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l285_2425caa580_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l286_8dc26dbca8_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l284_dfa7d30a39_1.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("ids_3562")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l288_8122bdc4d3_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_31)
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
                                    value_33 = local_t2p_l288_8122bdc4d3_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = "map"
                                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_35,))
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_34, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l289_4cb4af9464_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_38)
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
                                    value_40 = local_t2p_l288_8122bdc4d3_31
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l289_4cb4af9464_38
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_41, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l290_3751000242_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l290_3751000242_44)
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
                                value_46 = local_t2p_l290_3751000242_44
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l288_8122bdc4d3_31
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l289_4cb4af9464_38
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = _Cell("")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l284_dfa7d30a39_1.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l284_dfa7d30a39_1.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell("newMap_3425")
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_59, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = local_t2p_l283_a60f7df81f_0.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        def value_65(capture0, capture1, capture2):
                                            def invoke(argument3, argument4):
                                                return unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_66 = capture0.get()
                                                value_67 = _storage._copy_1aae260824799b(value_66, True)
                                                value_68 = _Cell(value_67)
                                                value_69 = capture1.get()
                                                value_70 = _Cell(value_69)
                                                value_71 = capture2.get()
                                                value_72 = _Cell(value_71)
                                                return value_65(value_68, value_70, value_72)
                                            return _Function(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38, invoke, clone, state._function_code(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_as_602a2d7b38), (state, capture0, capture1, capture2,))
                                        value_73 = _roots.keep(value_65(value_57, value_62, value_64))
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_72028____c2dec2220f(state, value_52, value_53, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _roots.keep(_Vector([value_76], 1))
                                        local_t2p_l291_5809a249c8_77 = _roots.bind(_Cell(value_77))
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
                                    value_79 = _roots.keep(local_t2p_l291_5809a249c8_77)
                                    value_80 = value_79
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_47, value_49, value_51, value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = value_82
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _roots.keep(_Vector([value_84], 1))
                            local_t2p_l292_88a9b18506_85 = _roots.bind(_Cell(value_85))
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
                        value_87 = _roots.keep(local_t2p_l292_88a9b18506_85)
                        value_88 = value_87
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_23, value_25, value_27, value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_92)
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
                value_94 = local_t2p_l284_dfa7d30a39_1.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l283_a60f7df81f_0.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                def value_98(capture0):
                    def invoke(argument1):
                        return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0(state, capture0, _Cell(argument1))
                    def clone():
                        value_99 = capture0.get()
                        value_100 = _Cell(value_99)
                        return value_98(value_100)
                    return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_3de42ff2f0), (state, capture0,))
                value_101 = _roots.keep(value_98(value_97))
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_95, value_102)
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

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369(state, local_t2p_l363_609a962c3d_0, local_t2p_l364_986e6144f4_1) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369, unit_5f712ce56f7a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_c as unit_5f712ce56f7a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_cd064d5369 = True
    with state._heap.frame(state, (local_t2p_l363_609a962c3d_0, local_t2p_l364_986e6144f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l364_986e6144f4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("config_3184")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l364_986e6144f4_1.get()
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
                value_11 = local_t2p_l364_986e6144f4_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l363_609a962c3d_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894, invoke, clone, state._function_code(unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_e51d021894), (state, capture0,))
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
