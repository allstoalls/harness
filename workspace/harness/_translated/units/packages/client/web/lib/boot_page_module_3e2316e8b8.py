# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_337fda5534217c0a8b6d74a179ba560c_77d58850fa = False
def fn_t2p_css_337fda5534217c0a8b6d74a179ba560c_77d58850fa(state):
    "Generated function: fn_t2p_css_337fda5534217c0a8b6d74a179ba560c_77d58850fa"
    global _linked_fn_t2p_css_337fda5534217c0a8b6d74a179ba560c_77d58850fa, unit_1f3db1148856
    if not _linked_fn_t2p_css_337fda5534217c0a8b6d74a179ba560c_77d58850fa:
        from pcc_web.runtime.units.runtime_source import styles_2ea0f02131 as unit_1f3db1148856
        _linked_fn_t2p_css_337fda5534217c0a8b6d74a179ba560c_77d58850fa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("boot", "card", "wordmark", "hint", "spinner", "spin", "failed", "failedTitle", "failedItem",)]
                        value_2 = _Vector(value_1, 9)
                        local_t2p_l0_f2d30b3280_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l0_f2d30b3280_2)
                    value_5 = value_4
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = [_Cell(item) for item in ("_boot_so0he_3", "_card_so0he_24", "_wordmark_so0he_31", "_hint_so0he_39", "_spinner_so0he_45", "_spin_so0he_45", "_failed_so0he_73", "_failedTitle_so0he_80", "_failedItem_so0he_87",)]
                        value_8 = _Vector(value_7, 9)
                        local_t2p_l1_135d58562b_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l1_135d58562b_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("object")
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = [_Cell(item) for item in ("boot", "card", "wordmark", "hint", "spinner", "spin", "failed", "failedTitle", "failedItem",)]
                        value_15 = _Vector(value_14, 9)
                        local_t2p_l2_2f5406a576_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l2_2f5406a576_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = [_Cell(item) for item in ("_boot_so0he_3", "_card_so0he_24", "_wordmark_so0he_31", "_hint_so0he_39", "_spinner_so0he_45", "_spin_so0he_45", "_failed_so0he_73", "_failedTitle_so0he_80", "_failedItem_so0he_87",)]
                        value_21 = _Vector(value_20, 9)
                        local_t2p_l3_4724bf89c3_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l3_4724bf89c3_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = [_Cell(item) for item in (False, False, False, False, False, False, False, False, False,)]
                        value_27 = _Vector(value_26, 9)
                        local_t2p_l4_683efe3e44_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l4_683efe3e44_27)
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
