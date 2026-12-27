# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34, unit_29f6652d3145, unit_5d9771473774, unit_6c5b35cf2654, unit_c29ca5dca329, unit_dbeee1d3e2c3, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34:
        from harness._translated.units.vendor.cosmokit.src import array_0db72910a2 as unit_29f6652d3145
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        from harness._translated.units.vendor.cosmokit.src import time_f0552954c7 as unit_6c5b35cf2654
        from harness._translated.units.vendor.cosmokit.src import string_f422c61a4a as unit_c29ca5dca329
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
                value_12 = _Cell(value_11)
                value_13 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12], 6)
                local_t2p_l1_135d58562b_13 = _roots.bind(_Cell(value_13))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l1_135d58562b_13
                _roots.operands[0].append(value_15)
                return value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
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
                value_4 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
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
                value_7 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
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

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393(state)
                    def clone():
                        return value_1()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966(state)
                    def clone():
                        return value_11()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7(state)
                    def clone():
                        return value_16()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2(state)
                    def clone():
                        return value_21()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d(state)
                    def clone():
                        return value_26()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30], 6))
                local_t2p_l2_2f5406a576_31 = _roots.bind(_Cell(value_31))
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
                value_33 = local_t2p_l2_2f5406a576_31
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8"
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

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393, unit_29f6652d3145
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393:
        from harness._translated.units.vendor.cosmokit.src import array_0db72910a2 as unit_29f6652d3145
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966, unit_dbeee1d3e2c3
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966:
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7, unit_c29ca5dca329
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7:
        from harness._translated.units.vendor.cosmokit.src import string_f422c61a4a as unit_c29ca5dca329
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2, unit_6c5b35cf2654
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2:
        from harness._translated.units.vendor.cosmokit.src import time_f0552954c7 as unit_6c5b35cf2654
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d, unit_5d9771473774
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d:
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_vendor_cosmokit_src_index_ts_t2p_module__3171522f8e(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__3171522f8e"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306 = False
def fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306"
    global _linked_fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e), (state, ))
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
                value_10 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8), (state, ))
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
                value_19 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cosmokit/src/index.ts")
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

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06 = True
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

def fn_vendor_cosmokit_src_index_ts__initializa_53279feae0(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_index_ts__initializa_53279feae0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306(state)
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
