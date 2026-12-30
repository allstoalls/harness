# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8 = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8(state) -> None:
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8, unit_3d0c4d3b503e, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_0145b26966.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l1_135d58562b_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_3)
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
                    value_5 = local_t2p_l1_135d58562b_3
                    value_6 = value_5
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_7)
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

def fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l2_2f5406a576_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l2_2f5406a576_1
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

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba(state) -> None:
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.get()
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
                value_4 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.get()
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
                value_7 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.get()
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

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7 = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7, unit_5f1acd6a945c
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a(state)
                    def clone():
                        return value_5()
                    return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l3_4724bf89c3_10 = _roots.bind(_Cell(value_10))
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
                value_12 = local_t2p_l3_4724bf89c3_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l4_683efe3e44_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l4_683efe3e44_1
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

def fn____vite_external_9aeb8d59b4d483ca6298e9a_8e43d3d6cf(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_8e43d3d6cf"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_0145b26966.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128 = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128(state) -> None:
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0(state)
                    def clone():
                        return value_3()
                    return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8(state)
                    def clone():
                        return value_6()
                    return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8), (state, ))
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
                value_10 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7(state)
                    def clone():
                        return value_12()
                    return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433(state)
                    def clone():
                        return value_15()
                    return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941 = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941 = True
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

def fn____vite_external_9aeb8d59b4d483ca6298e9a_bd03631726(state) -> None:
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_bd03631726"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128(state)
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
