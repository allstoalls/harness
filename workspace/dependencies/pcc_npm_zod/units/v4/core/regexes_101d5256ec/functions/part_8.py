# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7, unit_c5fed1039dd5, unit_f897812d1b32
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_9 as unit_f897812d1b32
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7 = True
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l101_11840e347f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l103_c6600a5705_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l100_b145b592de_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l103_c6600a5705_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_af923ca880(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c5cc63e677.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62 = False
def fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a57056f289.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_20d56307a7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7244fae0a1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4d09155e9d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d021a2d206 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d021a2d206(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d021a2d206"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d021a2d206, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d021a2d206:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d021a2d206 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("cuid")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2c72422da = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2c72422da(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2c72422da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2c72422da, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2c72422da:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2c72422da = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("cuid2")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d68b1389b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d68b1389b8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d68b1389b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d68b1389b8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d68b1389b8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d68b1389b8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("boolean")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c9f4047d32 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c9f4047d32(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c9f4047d32"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9f4047d32, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9f4047d32:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9f4047d32 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("sha512_base64")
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
