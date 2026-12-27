# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_packages_client_store_src_index_ts_t2p_m_2c0880b1ca(state) -> None:
    "Generated function: fn_packages_client_store_src_index_ts_t2p_m_2c0880b1ca"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd = False
def fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd(state):
    "Generated function: fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd"
    global _linked_fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd, unit_a0c58d14ad2f
    if not _linked_fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd:
        from harness._translated.units.packages.client.store.src.client import index_65d28b8bbb as unit_a0c58d14ad2f
        _linked_fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_packages_client_store_src_client_index_t_db13b6df91.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l1_135d58562b_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l1_135d58562b_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_src_index_ts_t2p_m_0a4d72b1b9 = False
def fn_packages_client_store_src_index_ts_t2p_m_0a4d72b1b9(state) -> None:
    "Generated function: fn_packages_client_store_src_index_ts_t2p_m_0a4d72b1b9"
    global _linked_fn_packages_client_store_src_index_ts_t2p_m_0a4d72b1b9, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_store_src_index_ts_t2p_m_0a4d72b1b9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_src_index_ts_t2p_m_0a4d72b1b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_store_src_index_ts_t2p_m_ca34deafe1.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
                value_4 = state.global_packages_client_store_src_index_ts_t2p_m_ca34deafe1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
                value_7 = state.global_packages_client_store_src_index_ts_t2p_m_ca34deafe1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

_linked_fn_packages_client_store_src_index_ts_t2p_m_69802939ce = False
def fn_packages_client_store_src_index_ts_t2p_m_69802939ce(state):
    "Generated function: fn_packages_client_store_src_index_ts_t2p_m_69802939ce"
    global _linked_fn_packages_client_store_src_index_ts_t2p_m_69802939ce, unit_5f1acd6a945c
    if not _linked_fn_packages_client_store_src_index_ts_t2p_m_69802939ce:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_store_src_index_ts_t2p_m_69802939ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd(state)
                    def clone():
                        return value_1()
                    return _Function(fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd, invoke, clone, state._function_code(fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _roots.keep(_Vector([value_5], 1))
                local_t2p_l2_2f5406a576_6 = _roots.bind(_Cell(value_6))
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
                value_8 = local_t2p_l2_2f5406a576_6
                _roots.operands[0].append(value_8)
                return value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_store_src_index_ts_t2p_m_ab83f8ad60(state):
    "Generated function: fn_packages_client_store_src_index_ts_t2p_m_ab83f8ad60"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd = False
def fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd(state):
    "Generated function: fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd"
    global _linked_fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd, unit_a0c58d14ad2f
    if not _linked_fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd:
        from harness._translated.units.packages.client.store.src.client import index_65d28b8bbb as unit_a0c58d14ad2f
        _linked_fn_packages_client_store_src_index_ts_t2p_m_0a1563a0dd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_store_src_client_index_t_db13b6df91.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_packages_client_store_src_index_ts_t2p_m_68b92e7cf9(state):
    "Generated function: fn_packages_client_store_src_index_ts_t2p_m_68b92e7cf9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_store_src_index_ts_t2p_m_ca34deafe1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_store_src_index_ts__init_bb1e28c38a = False
def fn_packages_client_store_src_index_ts__init_bb1e28c38a(state) -> None:
    "Generated function: fn_packages_client_store_src_index_ts__init_bb1e28c38a"
    global _linked_fn_packages_client_store_src_index_ts__init_bb1e28c38a, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_store_src_index_ts__init_bb1e28c38a:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_src_index_ts__init_bb1e28c38a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_store_src_index_ts_t2p_m_ca34deafe1.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd, invoke, clone, state._function_code(fn_packages_client_store_src_index_ts_t2p_m_4b84eb55fd), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_store_src_index_ts_t2p_m_2c0880b1ca(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_store_src_index_ts_t2p_m_2c0880b1ca, invoke, clone, state._function_code(fn_packages_client_store_src_index_ts_t2p_m_2c0880b1ca), (state, ))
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
                value_10 = state.global_packages_client_store_src_index_ts_t2p_m_ca34deafe1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_store_src_index_ts_t2p_m_69802939ce(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_store_src_index_ts_t2p_m_69802939ce, invoke, clone, state._function_code(fn_packages_client_store_src_index_ts_t2p_m_69802939ce), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_store_src_index_ts_t2p_m_ab83f8ad60(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_store_src_index_ts_t2p_m_ab83f8ad60, invoke, clone, state._function_code(fn_packages_client_store_src_index_ts_t2p_m_ab83f8ad60), (state, ))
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
                value_19 = state.global_packages_client_store_src_index_ts_t2p_m_ca34deafe1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages/client/store/src/index.ts")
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

_linked_fn_packages_client_store_src_index_ts_t2p_m_86266500f1 = False
def fn_packages_client_store_src_index_ts_t2p_m_86266500f1(state):
    "Generated function: fn_packages_client_store_src_index_ts_t2p_m_86266500f1"
    global _linked_fn_packages_client_store_src_index_ts_t2p_m_86266500f1, unit_fa6768f26563
    if not _linked_fn_packages_client_store_src_index_ts_t2p_m_86266500f1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_src_index_ts_t2p_m_86266500f1 = True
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

def fn_packages_client_store_src_index_ts__init_cb49d7e0af(state) -> None:
    "Generated function: fn_packages_client_store_src_index_ts__init_cb49d7e0af"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_store_src_index_ts__init_bb1e28c38a(state)
                return value_1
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
