# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_3169931f40 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3169931f40(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3169931f40"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3169931f40, unit_4e69d8882927, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3169931f40:
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3169931f40 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa3e22882 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9fa3e22882(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9fa3e22882"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa3e22882, unit_e27e44918856
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa3e22882:
        from pcc_npm_zod.units.v4.locales import da_bc0438016d as unit_e27e44918856
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa3e22882 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_32d2c71e04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_32d2c71e04(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_32d2c71e04"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_32d2c71e04, unit_127e8c24a0bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_32d2c71e04:
        from pcc_npm_zod.units.v4.locales import id_fcda321e7e as unit_127e8c24a0bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_32d2c71e04 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d456388258.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a27d7287f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a27d7287f5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a27d7287f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a27d7287f5, unit_540a41a2a18e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a27d7287f5:
        from pcc_npm_zod.units.v4.locales import ka_5bc3b3eaf4 as unit_540a41a2a18e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a27d7287f5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_001999c73f = False
def fn____npm_cache_packages_e149b34141797f1bdf_001999c73f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_001999c73f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_001999c73f, unit_b12354d4526c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_001999c73f:
        from pcc_npm_zod.units.v4.locales import ms_fc32eec254 as unit_b12354d4526c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_001999c73f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b0124a2ee0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_345c42d8b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_345c42d8b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_345c42d8b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_345c42d8b9, unit_2d41c47ceb41
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_345c42d8b9:
        from pcc_npm_zod.units.v4.locales import no_99dfc27c19 as unit_2d41c47ceb41
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_345c42d8b9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4df1b5b59b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_913d90228f = False
def fn____npm_cache_packages_e149b34141797f1bdf_913d90228f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_913d90228f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_913d90228f, unit_ba721ce511fa
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_913d90228f:
        from pcc_npm_zod.units.v4.locales import pt_BR_f1e074befb as unit_ba721ce511fa
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_913d90228f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e68a9a8f5b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_11903fac3d = False
def fn____npm_cache_packages_e149b34141797f1bdf_11903fac3d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_11903fac3d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_11903fac3d, unit_12b0ef02a5a8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_11903fac3d:
        from pcc_npm_zod.units.v4.locales import th_087c126677 as unit_12b0ef02a5a8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_11903fac3d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_69b63917e8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_66b0e92aac = False
def fn____npm_cache_packages_e149b34141797f1bdf_66b0e92aac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_66b0e92aac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_66b0e92aac, unit_4e69d8882927
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_66b0e92aac:
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_66b0e92aac = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
