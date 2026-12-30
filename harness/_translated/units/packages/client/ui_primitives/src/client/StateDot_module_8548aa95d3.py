# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_8d53aca18f = False
def fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_8d53aca18f(state):
    "Generated function: fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_8d53aca18f"
    global _linked_fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_8d53aca18f, unit_1f3db1148856
    if not _linked_fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_8d53aca18f:
        from pcc_web.runtime.units.runtime_source import styles_2ea0f02131 as unit_1f3db1148856
        _linked_fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_8d53aca18f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("dot", "spinner", "spinnerTrack", "spinnerArc", "spinnerRotor", "spinnerClip", "step",)]
                        value_2 = _Vector(value_1, 7)
                        local_t2p_l72901_df9c4b29c3_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l72901_df9c4b29c3_2)
                    value_5 = value_4
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = [_Cell(item) for item in ("_dot_1atid_2", "_spinner_1atid_38", "_spinnerTrack_1atid_61", "_spinnerArc_1atid_62", "_spinnerRotor_1atid_75", "_spinnerClip_1atid_86", "_step_1atid_181",)]
                        value_8 = _Vector(value_7, 7)
                        local_t2p_l72902_bee8bd8f3c_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l72902_bee8bd8f3c_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("object")
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = [_Cell(item) for item in ("dot", "spinner", "spinnerTrack", "spinnerArc", "spinnerRotor", "dsh-state-dot-rotate", "spinnerClip", "dsh-state-dot-breathe-left", "dsh-state-dot-breathe-right", "step",)]
                        value_15 = _Vector(value_14, 10)
                        local_t2p_l72903_f01e7e2744_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l72903_f01e7e2744_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = [_Cell(item) for item in ("_dot_1atid_2", "_spinner_1atid_38", "_spinnerTrack_1atid_61", "_spinnerArc_1atid_62", "_spinnerRotor_1atid_75", "_dsh-state-dot-rotate_1atid_1", "_spinnerClip_1atid_86", "_dsh-state-dot-breathe-left_1atid_1", "_dsh-state-dot-breathe-right_1atid_1", "_step_1atid_181",)]
                        value_21 = _Vector(value_20, 10)
                        local_t2p_l72904_c901695f0c_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l72904_c901695f0c_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = [_Cell(item) for item in (False, False, False, False, False, False, False, False, False, False,)]
                        value_27 = _Vector(value_26, 10)
                        local_t2p_l72905_f76087e407_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l72905_f76087e407_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_1f3db1148856.fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af(state, value_6, value_12, value_13, value_19, value_25, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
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

def fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_2fd147ddc1(state):
    "Generated function: fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_2fd147ddc1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_8d53aca18f(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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
