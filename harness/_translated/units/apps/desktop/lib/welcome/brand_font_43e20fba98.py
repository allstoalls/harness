# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_data_8d88ea2ee21320252b43e262965_9ebb2a60f7 = False
def fn_t2p_css_data_8d88ea2ee21320252b43e262965_9ebb2a60f7(state):
    "Generated function: fn_t2p_css_data_8d88ea2ee21320252b43e262965_9ebb2a60f7"
    global _linked_fn_t2p_css_data_8d88ea2ee21320252b43e262965_9ebb2a60f7, unit_0e067794d24b
    if not _linked_fn_t2p_css_data_8d88ea2ee21320252b43e262965_9ebb2a60f7:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_css_data_8d88ea2ee21320252b43e262965_9ebb2a60f7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("object", "object", "array", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "object", "array", "object", "string", "string", "string", "string", "string", "string", "string", "null", "string", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "object", "array", "object", "string", "string", "string", "string", "string", "string", "string", "null", "string", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "string", "object", "boolean", "string", "string", "object", "array", "object", "string", "string", "object", "array", "object", "string", "string", "string", "string", "string", "string", "string", "null", "string", "string", "string", "array", "object", "string", "number", "string", "string", "null", "string", "string", "string", "string", "object", "string", "number", "string", "string", "null", "string", "string", "string", "string", "object", "string", "number", "string", "string", "null", "string", "string", "string", "string",)]
                        value_2 = _Vector(value_1, 228)
                        local_t2p_l70579_9ab517e82e_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l70579_9ab517e82e_2)
                    value_5 = value_4
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = [_Cell(item) for item in ("", "", "", "", "", "", "", "false", "font-family", "Declaration", "", "", "", "String", "Montserrat", "Value", "", "false", "font-style", "Declaration", "", "", "", "normal", "Identifier", "Value", "", "false", "font-weight", "Declaration", "", "", "", "Number", "400", "Value", "", "false", "font-display", "Declaration", "", "", "", "swap", "Identifier", "Value", "", "false", "src", "Declaration", "", "", "", "Url", "./montserrat-regular.woff2", "", "", "", "String", "woff2", "format", "Function", "Value", "Block", "font-face", "null", "Atrule", "", "", "", "", "false", "font-family", "Declaration", "", "", "", "String", "Montserrat", "Value", "", "false", "font-style", "Declaration", "", "", "", "normal", "Identifier", "Value", "", "false", "font-weight", "Declaration", "", "", "", "Number", "300", "Value", "", "false", "font-display", "Declaration", "", "", "", "swap", "Identifier", "Value", "", "false", "src", "Declaration", "", "", "", "Url", "./montserrat-light.woff2", "", "", "", "String", "woff2", "format", "Function", "Value", "Block", "font-face", "null", "Atrule", "", "", "", "", "false", "font-family", "Declaration", "", "", "", "String", "Montserrat", "Value", "", "false", "font-style", "Declaration", "", "", "", "normal", "Identifier", "Value", "", "false", "font-weight", "Declaration", "", "", "", "Number", "500", "Value", "", "false", "font-display", "Declaration", "", "", "", "swap", "Identifier", "Value", "", "false", "src", "Declaration", "", "", "", "Url", "./montserrat-medium.woff2", "", "", "", "String", "woff2", "format", "Function", "Value", "Block", "font-face", "null", "Atrule", "StyleSheet", "/sources/deepseek-harness/apps/desktop/lib/welcome/brand-font.css", "", "", "/children/0/block/children/4/value/children/0", "62008", "url", "/sources/deepseek-harness/apps/desktop/lib/welcome/montserrat-regular.woff2", "null", "0f4a15e29a9535af580a64db967929a8d6b202fad9a467be390619a591d2c4c5", "./montserrat-regular.woff2", "/children/0/block/children/4/value/children/0", "captured-resource", "", "/children/1/block/children/4/value/children/0", "61548", "url", "/sources/deepseek-harness/apps/desktop/lib/welcome/montserrat-light.woff2", "null", "da25f1327eb1dcc70c193897b5d7e00d31821d9518c0a49e073ff50d97a3f10a", "./montserrat-light.woff2", "/children/1/block/children/4/value/children/0", "captured-resource", "", "/children/2/block/children/4/value/children/0", "62148", "url", "/sources/deepseek-harness/apps/desktop/lib/welcome/montserrat-medium.woff2", "null", "8a81ca6f05cb6831d5487e4b287ce5a625a718c39226b736f155900adc394166", "./montserrat-medium.woff2", "/children/2/block/children/4/value/children/0", "captured-resource",)]
                        value_8 = _Vector(value_7, 228)
                        local_t2p_l70580_60a11ddea7_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l70580_60a11ddea7_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = [_Cell(item) for item in ("", "ast", "children", "", "block", "children", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "", "important", "property", "type", "value", "children", "", "name", "type", "type", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "", "important", "property", "type", "value", "children", "", "name", "type", "type", "", "important", "property", "type", "value", "children", "", "type", "value", "", "children", "", "type", "value", "name", "type", "type", "type", "name", "prelude", "type", "", "block", "children", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "", "important", "property", "type", "value", "children", "", "name", "type", "type", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "", "important", "property", "type", "value", "children", "", "name", "type", "type", "", "important", "property", "type", "value", "children", "", "type", "value", "", "children", "", "type", "value", "name", "type", "type", "type", "name", "prelude", "type", "", "block", "children", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "", "important", "property", "type", "value", "children", "", "name", "type", "type", "", "important", "property", "type", "value", "children", "", "type", "value", "type", "", "important", "property", "type", "value", "children", "", "name", "type", "type", "", "important", "property", "type", "value", "children", "", "type", "value", "", "children", "", "type", "value", "name", "type", "type", "type", "name", "prelude", "type", "type", "path", "references", "", "address", "bytes", "kind", "path", "prelude", "sha256", "specifier", "specifier_address", "status", "", "address", "bytes", "kind", "path", "prelude", "sha256", "specifier", "specifier_address", "status", "", "address", "bytes", "kind", "path", "prelude", "sha256", "specifier", "specifier_address", "status",)]
                        value_14 = _Vector(value_13, 228)
                        local_t2p_l70581_8b4e3e4e1c_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l70581_8b4e3e4e1c_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = [_Cell(item) for item in (-1.0, 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 6.0, 6.0, 6.0, 10.0, 11.0, 12.0, 12.0, 10.0, 5.0, 16.0, 16.0, 16.0, 16.0, 20.0, 21.0, 22.0, 22.0, 20.0, 5.0, 26.0, 26.0, 26.0, 26.0, 30.0, 31.0, 32.0, 32.0, 30.0, 5.0, 36.0, 36.0, 36.0, 36.0, 40.0, 41.0, 42.0, 42.0, 40.0, 5.0, 46.0, 46.0, 46.0, 46.0, 50.0, 51.0, 52.0, 52.0, 51.0, 55.0, 56.0, 57.0, 57.0, 55.0, 55.0, 50.0, 4.0, 3.0, 3.0, 3.0, 2.0, 67.0, 68.0, 69.0, 70.0, 70.0, 70.0, 70.0, 74.0, 75.0, 76.0, 76.0, 74.0, 69.0, 80.0, 80.0, 80.0, 80.0, 84.0, 85.0, 86.0, 86.0, 84.0, 69.0, 90.0, 90.0, 90.0, 90.0, 94.0, 95.0, 96.0, 96.0, 94.0, 69.0, 100.0, 100.0, 100.0, 100.0, 104.0, 105.0, 106.0, 106.0, 104.0, 69.0, 110.0, 110.0, 110.0, 110.0, 114.0, 115.0, 116.0, 116.0, 115.0, 119.0, 120.0, 121.0, 121.0, 119.0, 119.0, 114.0, 68.0, 67.0, 67.0, 67.0, 2.0, 131.0, 132.0, 133.0, 134.0, 134.0, 134.0, 134.0, 138.0, 139.0, 140.0, 140.0, 138.0, 133.0, 144.0, 144.0, 144.0, 144.0, 148.0, 149.0, 150.0, 150.0, 148.0, 133.0, 154.0, 154.0, 154.0, 154.0, 158.0, 159.0, 160.0, 160.0, 158.0, 133.0, 164.0, 164.0, 164.0, 164.0, 168.0, 169.0, 170.0, 170.0, 168.0, 133.0, 174.0, 174.0, 174.0, 174.0, 178.0, 179.0, 180.0, 180.0, 179.0, 183.0, 184.0, 185.0, 185.0, 183.0, 183.0, 178.0, 132.0, 131.0, 131.0, 131.0, 1.0, 0.0, 0.0, 197.0, 198.0, 198.0, 198.0, 198.0, 198.0, 198.0, 198.0, 198.0, 198.0, 197.0, 208.0, 208.0, 208.0, 208.0, 208.0, 208.0, 208.0, 208.0, 208.0, 197.0, 218.0, 218.0, 218.0, 218.0, 218.0, 218.0, 218.0, 218.0, 218.0,)]
                        value_20 = _Vector(value_19, 228)
                        local_t2p_l70582_b4466f10a5_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l70582_b4466f10a5_20)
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
