# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_17e50e8f3b = False
def fn____npm_cache_packages_e149b34141797f1bdf_17e50e8f3b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_17e50e8f3b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_17e50e8f3b, unit_c71fd67f6eb3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_17e50e8f3b:
        from pcc_npm_zod.units.v4.locales import source_is_a937e50257 as unit_c71fd67f6eb3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_17e50e8f3b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1a1271a18a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_22e702b92a = False
def fn____npm_cache_packages_e149b34141797f1bdf_22e702b92a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_22e702b92a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_22e702b92a, unit_b360ba46da01
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_22e702b92a:
        from pcc_npm_zod.units.v4.locales import pt_c692c2ba3a as unit_b360ba46da01
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_22e702b92a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_382b2d9a71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_382b2d9a71(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_382b2d9a71"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_382b2d9a71, unit_483402360ed4, unit_4e69d8882927, unit_57b495f85458, unit_5f1acd6a945c, unit_b29fd4f0bfe6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_382b2d9a71:
        from pcc_npm_zod.units.v4.locales.index_d4b8b20f21.functions import part_7 as unit_483402360ed4
        from pcc_npm_zod.units.v4.locales import index_d4b8b20f21 as unit_4e69d8882927
        from pcc_npm_zod.units.v4.locales.index_d4b8b20f21.functions import part_e as unit_57b495f85458
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.locales.index_d4b8b20f21.functions import part_f as unit_b29fd4f0bfe6
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_382b2d9a71 = True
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
                def value_3():
                    def invoke():
                        return unit_483402360ed4.fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b(state)
                    def clone():
                        return value_3()
                    return _Function(unit_483402360ed4.fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b, invoke, clone, state._function_code(unit_483402360ed4.fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_b29fd4f0bfe6.fn____npm_cache_packages_e149b34141797f1bdf_33898ed51e(state)
                    def clone():
                        return value_6()
                    return _Function(unit_b29fd4f0bfe6.fn____npm_cache_packages_e149b34141797f1bdf_33898ed51e, invoke, clone, state._function_code(unit_b29fd4f0bfe6.fn____npm_cache_packages_e149b34141797f1bdf_33898ed51e), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_d293eddad6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_57b495f85458.fn____npm_cache_packages_e149b34141797f1bdf_488c50af46(state)
                    def clone():
                        return value_12()
                    return _Function(unit_57b495f85458.fn____npm_cache_packages_e149b34141797f1bdf_488c50af46, invoke, clone, state._function_code(unit_57b495f85458.fn____npm_cache_packages_e149b34141797f1bdf_488c50af46), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_483402360ed4.fn____npm_cache_packages_e149b34141797f1bdf_a9c17e3fd7(state)
                    def clone():
                        return value_15()
                    return _Function(unit_483402360ed4.fn____npm_cache_packages_e149b34141797f1bdf_a9c17e3fd7, invoke, clone, state._function_code(unit_483402360ed4.fn____npm_cache_packages_e149b34141797f1bdf_a9c17e3fd7), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dda31ccd7d = False
def fn____npm_cache_packages_e149b34141797f1bdf_dda31ccd7d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dda31ccd7d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dda31ccd7d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dda31ccd7d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dda31ccd7d = True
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
