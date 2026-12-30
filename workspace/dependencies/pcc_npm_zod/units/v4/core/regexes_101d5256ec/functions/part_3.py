# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_889d6c311b = False
def fn____npm_cache_packages_e149b34141797f1bdf_889d6c311b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_889d6c311b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_889d6c311b, unit_0fd696333616, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_889d6c311b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_889d6c311b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3cc37c5725.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3f898a51bb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b914cf68f7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e = False
def fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bdb18c8dc2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_838168de86.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_16fed304f5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2c6f004111.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_732bff738e = False
def fn____npm_cache_packages_e149b34141797f1bdf_732bff738e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_732bff738e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_732bff738e, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_732bff738e:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_732bff738e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c9d875eeee.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_72a55f4ac8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_72a55f4ac8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_72a55f4ac8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_72a55f4ac8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_72a55f4ac8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_72a55f4ac8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("hostname")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_99a46ca460 = False
def fn____npm_cache_packages_e149b34141797f1bdf_99a46ca460(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_99a46ca460"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_99a46ca460, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_99a46ca460:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_99a46ca460 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("anyString")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_81d1e1f829 = False
def fn____npm_cache_packages_e149b34141797f1bdf_81d1e1f829(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_81d1e1f829"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_81d1e1f829, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_81d1e1f829:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_81d1e1f829 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("md5_hex")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2efed7465b = False
def fn____npm_cache_packages_e149b34141797f1bdf_2efed7465b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2efed7465b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2efed7465b, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2efed7465b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2efed7465b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("sha256_base64url")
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
