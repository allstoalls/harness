# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_85ec399e35a48b203ed52830bac94b48_232c7d6e31 = False
def fn_t2p_css_85ec399e35a48b203ed52830bac94b48_232c7d6e31(state):
    "Generated function: fn_t2p_css_85ec399e35a48b203ed52830bac94b48_232c7d6e31"
    global _linked_fn_t2p_css_85ec399e35a48b203ed52830bac94b48_232c7d6e31, unit_1f3db1148856
    if not _linked_fn_t2p_css_85ec399e35a48b203ed52830bac94b48_232c7d6e31:
        from pcc_web.runtime.units.runtime_source import styles_2ea0f02131 as unit_1f3db1148856
        _linked_fn_t2p_css_85ec399e35a48b203ed52830bac94b48_232c7d6e31 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("toast", "icon", "success", "text", "action",)]
                        value_2 = _Vector(value_1, 5)
                        local_t2p_l46309_f51d6ea0fa_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l46309_f51d6ea0fa_2)
                    value_5 = _roots.keep(value_4)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = [_Cell(item) for item in ("_toast_hr9yd_6", "_icon_hr9yd_40", "_success_hr9yd_47", "_text_hr9yd_51", "_action_hr9yd_55",)]
                        value_8 = _Vector(value_7, 5)
                        local_t2p_l46310_b874c937ce_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l46310_b874c937ce_8)
                    value_11 = _roots.keep(value_10)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("object")
                _roots.operands[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = [_Cell(item) for item in ("toast", "dsh-toast-in", "dsh-toast-fade", "icon", "success", "text", "action",)]
                        value_15 = _Vector(value_14, 7)
                        local_t2p_l46311_72fe58f92f_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l46311_72fe58f92f_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = [_Cell(item) for item in ("_toast_hr9yd_6", "_dsh-toast-in_hr9yd_1", "_dsh-toast-fade_hr9yd_1", "_icon_hr9yd_40", "_success_hr9yd_47", "_text_hr9yd_51", "_action_hr9yd_55",)]
                        value_21 = _Vector(value_20, 7)
                        local_t2p_l46312_d335ea284d_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l46312_d335ea284d_21)
                    value_24 = _roots.keep(value_23)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = [_Cell(item) for item in (False, False, False, False, False, False, False,)]
                        value_27 = _Vector(value_26, 7)
                        local_t2p_l46313_9712b14651_27 = _roots.bind(_Cell(value_27))
                    finally:
                        _roots.heap.poll()
                    value_29 = _roots.keep(local_t2p_l46313_9712b14651_27)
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

def fn_t2p_css_85ec399e35a48b203ed52830bac94b48_e3ad84a1f9(state):
    "Generated function: fn_t2p_css_85ec399e35a48b203ed52830bac94b48_e3ad84a1f9"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_css_85ec399e35a48b203ed52830bac94b48_232c7d6e31(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
