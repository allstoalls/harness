# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_data_339b1e8c3cbff8f425c4c3e447b_7faa44d7f9 = False
def fn_t2p_css_data_339b1e8c3cbff8f425c4c3e447b_7faa44d7f9(state):
    "Generated function: fn_t2p_css_data_339b1e8c3cbff8f425c4c3e447b_7faa44d7f9"
    global _linked_fn_t2p_css_data_339b1e8c3cbff8f425c4c3e447b_7faa44d7f9, unit_0e067794d24b
    if not _linked_fn_t2p_css_data_339b1e8c3cbff8f425c4c3e447b_7faa44d7f9:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_css_data_339b1e8c3cbff8f425c4c3e447b_7faa44d7f9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("object", "object", "array", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "string", "object", "array", "object", "array", "object", "null", "string", "string", "string", "string", "string", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "string", "object", "array", "object", "array", "object", "string", "string", "string", "string", "string", "object", "object", "array", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "string", "object", "array", "object", "array", "object", "null", "string", "string", "string", "string", "string", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "string", "object", "array", "object", "array", "object", "string", "string", "string", "string", "string", "string", "string", "object", "array", "object", "array", "object", "object", "array", "object", "string", "string", "string", "object", "string", "string", "string", "string", "null", "null", "string", "string", "string", "string", "string", "string", "array",)]
                        value_2 = _Vector(value_1, 151)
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
                        value_7 = [_Cell(item) for item in ("", "", "", "", "", "", "", "false", "color-scheme", "Declaration", "", "", "", "light", "Identifier", "Value", "Block", "", "", "", "", "", "null", "root", "PseudoClassSelector", "Selector", "SelectorList", "Rule", "", "", "", "", "false", "background-color", "Declaration", "", "", "", "Hash", "fff", "Value", "", "false", "--dsh-boot-bg", "Declaration", "", "", "", "Hash", "fff", "Value", "Block", "", "", "", "", "", "body", "TypeSelector", "Selector", "SelectorList", "Rule", "", "", "", "", "", "", "", "false", "color-scheme", "Declaration", "", "", "", "dark", "Identifier", "Value", "Block", "", "", "", "", "", "null", "root", "PseudoClassSelector", "Selector", "SelectorList", "Rule", "", "", "", "", "false", "background-color", "Declaration", "", "", "", "Hash", "151517", "Value", "", "false", "--dsh-boot-bg", "Declaration", "", "", "", "Hash", "151517", "Value", "Block", "", "", "", "", "", "body", "TypeSelector", "Selector", "SelectorList", "Rule", "Block", "media", "", "", "", "", "", "", "", "", "media", "prefers-color-scheme", "Feature", "", "dark", "Identifier", "media", "Condition", "null", "null", "MediaQuery", "MediaQueryList", "AtrulePrelude", "Atrule", "StyleSheet", "native-index-asset:theme.css", "",)]
                        value_8 = _Vector(value_7, 151)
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
                with _roots.heap.scope_context:
                    try:
                        value_13 = [_Cell(item) for item in ("", "ast", "children", "", "block", "children", "", "important", "property", "type", "value", "children", "", "name", "type", "type", "type", "prelude", "children", "", "children", "", "children", "name", "type", "type", "type", "type", "", "block", "children", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "type", "prelude", "children", "", "children", "", "name", "type", "type", "type", "type", "", "block", "children", "", "block", "children", "", "important", "property", "type", "value", "children", "", "name", "type", "type", "type", "prelude", "children", "", "children", "", "children", "name", "type", "type", "type", "type", "", "block", "children", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "type", "prelude", "children", "", "children", "", "name", "type", "type", "type", "type", "type", "name", "prelude", "children", "", "children", "", "condition", "children", "", "kind", "name", "type", "value", "name", "type", "kind", "type", "mediaType", "modifier", "type", "type", "type", "type", "type", "path", "references",)]
                        value_14 = _Vector(value_13, 151)
                        local_t2p_l2_2f5406a576_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l2_2f5406a576_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = [_Cell(item) for item in (-1.0, 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 6.0, 6.0, 6.0, 10.0, 11.0, 12.0, 12.0, 10.0, 4.0, 3.0, 17.0, 18.0, 19.0, 20.0, 21.0, 21.0, 21.0, 19.0, 17.0, 3.0, 2.0, 28.0, 29.0, 30.0, 31.0, 31.0, 31.0, 31.0, 35.0, 36.0, 37.0, 37.0, 35.0, 30.0, 41.0, 41.0, 41.0, 41.0, 45.0, 46.0, 47.0, 47.0, 45.0, 29.0, 28.0, 52.0, 53.0, 54.0, 55.0, 56.0, 56.0, 54.0, 52.0, 28.0, 2.0, 62.0, 63.0, 64.0, 65.0, 66.0, 67.0, 68.0, 68.0, 68.0, 68.0, 72.0, 73.0, 74.0, 74.0, 72.0, 66.0, 65.0, 79.0, 80.0, 81.0, 82.0, 83.0, 83.0, 83.0, 81.0, 79.0, 65.0, 64.0, 90.0, 91.0, 92.0, 93.0, 93.0, 93.0, 93.0, 97.0, 98.0, 99.0, 99.0, 97.0, 92.0, 103.0, 103.0, 103.0, 103.0, 107.0, 108.0, 109.0, 109.0, 107.0, 91.0, 90.0, 114.0, 115.0, 116.0, 117.0, 118.0, 118.0, 116.0, 114.0, 90.0, 63.0, 62.0, 62.0, 126.0, 127.0, 128.0, 129.0, 130.0, 131.0, 132.0, 133.0, 133.0, 133.0, 133.0, 137.0, 137.0, 131.0, 131.0, 130.0, 130.0, 130.0, 128.0, 126.0, 62.0, 1.0, 0.0, 0.0,)]
                        value_20 = _Vector(value_19, 151)
                        local_t2p_l3_4724bf89c3_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l3_4724bf89c3_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssData_421____71a1657a49(state, value_6, value_12, value_18, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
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
