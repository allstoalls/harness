# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_e885b41bda = False
def fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_e885b41bda(state):
    "Generated function: fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_e885b41bda"
    global _linked_fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_e885b41bda, unit_1f3db1148856
    if not _linked_fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_e885b41bda:
        from pcc_web.runtime.units.runtime_source import styles_2ea0f02131 as unit_1f3db1148856
        _linked_fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_e885b41bda = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("dot", "spinner", "spinnerMotion", "spinnerTrack", "spinnerArc", "step",)]
                        value_2 = _Vector(value_1, 6)
                        local_t2p_l46316_e259bd2ed5_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l46316_e259bd2ed5_2)
                    value_5 = _roots.keep(value_4)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = [_Cell(item) for item in ("_dot_1i3xo_2", "_spinner_1i3xo_37", "_spinnerMotion_1i3xo_42", "_spinnerTrack_1i3xo_47", "_spinnerArc_1i3xo_48", "_step_1i3xo_97",)]
                        value_8 = _Vector(value_7, 6)
                        local_t2p_l46317_b5d7d10f46_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l46317_b5d7d10f46_8)
                    value_11 = _roots.keep(value_10)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("object")
                _roots.operands[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = [_Cell(item) for item in ("dot", "spinner", "spinnerMotion", "dsh-state-dot-spin", "spinnerTrack", "spinnerArc", "dsh-state-dot-dash", "step",)]
                        value_15 = _Vector(value_14, 8)
                        local_t2p_l46318_f74f8ebd29_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l46318_f74f8ebd29_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = [_Cell(item) for item in ("_dot_1i3xo_2", "_spinner_1i3xo_37", "_spinnerMotion_1i3xo_42", "_dsh-state-dot-spin_1i3xo_1", "_spinnerTrack_1i3xo_47", "_spinnerArc_1i3xo_48", "_dsh-state-dot-dash_1i3xo_1", "_step_1i3xo_97",)]
                        value_21 = _Vector(value_20, 8)
                        local_t2p_l46319_176cb766a8_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l46319_176cb766a8_21)
                    value_24 = _roots.keep(value_23)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = [_Cell(item) for item in (False, False, False, False, False, False, False, False,)]
                        value_27 = _Vector(value_26, 8)
                        local_t2p_l46320_1a26aead8f_27 = _roots.bind(_Cell(value_27))
                    finally:
                        _roots.heap.poll()
                    value_29 = _roots.keep(local_t2p_l46320_1a26aead8f_27)
                    value_30 = _roots.keep(value_29)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("")
                _roots.operands[-1].append(value_32)
                value_33 = unit_1f3db1148856.fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af(state, value_6, value_12, value_13, value_19, value_25, value_31, value_32)
                _roots.operands[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_347082e873(state):
    "Generated function: fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_347082e873"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_e885b41bda(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
