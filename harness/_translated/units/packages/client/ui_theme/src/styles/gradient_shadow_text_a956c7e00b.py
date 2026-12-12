# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_8e7cef5f32 = False
def fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_8e7cef5f32(state):
    "Generated function: fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_8e7cef5f32"
    global _linked_fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_8e7cef5f32, unit_1f3db1148856
    if not _linked_fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_8e7cef5f32:
        from pcc_web.runtime.units.runtime_source import styles_2ea0f02131 as unit_1f3db1148856
        _linked_fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_8e7cef5f32 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46302_f24539a6b0_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46302_f24539a6b0_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l46303_695fbc20fa_6 = _roots.bind(_Cell(value_6))
                    finally:
                        _roots.heap.poll()
                    value_8 = _roots.keep(local_t2p_l46303_695fbc20fa_6)
                    value_9 = _roots.keep(value_8)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("none")
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l46304_9baf5a02d8_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l46304_9baf5a02d8_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                with _roots.heap.scope_context:
                    try:
                        value_17 = _Vector([], 0)
                        local_t2p_l46305_4f64ddf5d4_17 = _roots.bind(_Cell(value_17))
                    finally:
                        _roots.heap.poll()
                    value_19 = _roots.keep(local_t2p_l46305_4f64ddf5d4_17)
                    value_20 = _roots.keep(value_19)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l46306_1250087080_22 = _roots.bind(_Cell(value_22))
                    finally:
                        _roots.heap.poll()
                    value_24 = _roots.keep(local_t2p_l46306_1250087080_22)
                    value_25 = _roots.keep(value_24)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("")
                _roots.operands[-1].append(value_27)
                value_28 = unit_1f3db1148856.fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af(state, value_5, value_10, value_11, value_16, value_21, value_26, value_27)
                _roots.operands[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_10ad15478a(state):
    "Generated function: fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_10ad15478a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_8e7cef5f32(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
