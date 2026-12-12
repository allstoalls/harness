# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_data_eff98bb30a19c09fcdf4ab45a34_2145876b1b = False
def fn_t2p_css_data_eff98bb30a19c09fcdf4ab45a34_2145876b1b(state):
    "Generated function: fn_t2p_css_data_eff98bb30a19c09fcdf4ab45a34_2145876b1b"
    global _linked_fn_t2p_css_data_eff98bb30a19c09fcdf4ab45a34_2145876b1b, unit_0e067794d24b
    if not _linked_fn_t2p_css_data_eff98bb30a19c09fcdf4ab45a34_2145876b1b:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_css_data_eff98bb30a19c09fcdf4ab45a34_2145876b1b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("object", "object", "array", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "array", "object", "string", "string", "object", "string", "string", "object", "string", "string", "object", "array", "object", "string", "string", "object", "string", "string", "object", "string", "string", "string", "string", "object", "string", "string", "object", "string", "string", "object", "string", "string", "string", "string", "string", "string", "object", "array", "object", "array", "object", "null", "string", "string", "string", "string", "string", "object", "object", "array", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "array", "object", "string", "string", "object", "string", "string", "object", "string", "string", "object", "array", "object", "string", "string", "object", "string", "string", "object", "string", "string", "string", "string", "object", "string", "string", "object", "string", "string", "object", "string", "string", "string", "string", "string", "string", "object", "array", "object", "array", "object", "null", "string", "string", "object", "array", "object", "array", "object", "array", "object", "null", "null", "object", "string", "string", "string", "null", "string", "string", "string", "string", "string", "string", "string", "string", "string", "object", "array", "object", "array", "object", "object", "array", "object", "string", "string", "string", "object", "string", "string", "string", "string", "null", "null", "string", "string", "string", "string", "object", "object", "array", "object", "boolean", "string", "string", "object", "array", "object", "array", "object", "string", "string", "object", "string", "string", "object", "string", "string", "object", "array", "object", "string", "string", "object", "string", "string", "object", "string", "string", "string", "string", "object", "string", "string", "object", "string", "string", "object", "string", "string", "string", "string", "string", "string", "object", "array", "object", "array", "object", "string", "string", "object", "null", "null", "object", "string", "string", "string", "null", "string", "string", "string", "string", "string", "array",)]
                        value_2 = _Vector(value_1, 229)
                        local_t2p_l44891_468e2aeec5_2 = _roots.bind(_Cell(value_2))
                    finally:
                        _roots.heap.poll()
                    value_4 = _roots.keep(local_t2p_l44891_468e2aeec5_2)
                    value_5 = _roots.keep(value_4)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = [_Cell(item) for item in ("", "", "", "", "", "", "", "false", "--dsw-desktop-window-tint", "Declaration", "", "", "", "", "", "in", "Identifier", "", "srgb", "Identifier", "", "Operator", ",", "", "", "", "Number", "255", "", "Number", "255", "", "Number", "255", "rgb", "Function", "", "Percentage", "40", "", "Operator", ",", "", "transparent", "Identifier", "color-mix", "Function", "Value", "Block", "", "", "", "", "", "null", "root", "PseudoClassSelector", "Selector", "SelectorList", "Rule", "", "", "", "", "", "", "", "false", "--dsw-desktop-window-tint", "Declaration", "", "", "", "", "", "in", "Identifier", "", "srgb", "Identifier", "", "Operator", ",", "", "", "", "Number", "24", "", "Number", "25", "", "Number", "28", "rgb", "Function", "", "Percentage", "50", "", "Operator", ",", "", "transparent", "Identifier", "color-mix", "Function", "Value", "Block", "", "", "", "", "", "null", "root", "PseudoClassSelector", "", "", "", "", "", "", "", "null", "null", "", "data-ds-theme-source", "Identifier", "AttributeSelector", "null", "Selector", "SelectorList", "not", "PseudoClassSelector", "Selector", "SelectorList", "Rule", "Block", "media", "", "", "", "", "", "", "", "", "media", "prefers-color-scheme", "Feature", "", "dark", "Identifier", "media", "Condition", "null", "null", "MediaQuery", "MediaQueryList", "AtrulePrelude", "Atrule", "", "", "", "", "false", "--dsw-desktop-window-tint", "Declaration", "", "", "", "", "", "in", "Identifier", "", "srgb", "Identifier", "", "Operator", ",", "", "", "", "Number", "24", "", "Number", "25", "", "Number", "28", "rgb", "Function", "", "Percentage", "50", "", "Operator", ",", "", "transparent", "Identifier", "color-mix", "Function", "Value", "Block", "", "", "", "", "", "body", "TypeSelector", "", "null", "null", "", "data-ds-dark-theme", "Identifier", "AttributeSelector", "null", "Selector", "SelectorList", "Rule", "StyleSheet", "/sources/deepseek-harness/apps/desktop/renderer/assets/window-material.css", "",)]
                        value_8 = _Vector(value_7, 229)
                        local_t2p_l44892_005770375b_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l44892_005770375b_8)
                    value_11 = _roots.keep(value_10)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = [_Cell(item) for item in ("", "ast", "children", "", "block", "children", "", "important", "property", "type", "value", "children", "", "children", "", "name", "type", "", "name", "type", "", "type", "value", "", "children", "", "type", "value", "", "type", "value", "", "type", "value", "name", "type", "", "type", "value", "", "type", "value", "", "name", "type", "name", "type", "type", "type", "prelude", "children", "", "children", "", "children", "name", "type", "type", "type", "type", "", "block", "children", "", "block", "children", "", "important", "property", "type", "value", "children", "", "children", "", "name", "type", "", "name", "type", "", "type", "value", "", "children", "", "type", "value", "", "type", "value", "", "type", "value", "name", "type", "", "type", "value", "", "type", "value", "", "name", "type", "name", "type", "type", "type", "prelude", "children", "", "children", "", "children", "name", "type", "", "children", "", "children", "", "children", "", "flags", "matcher", "name", "name", "type", "type", "value", "type", "type", "name", "type", "type", "type", "type", "type", "name", "prelude", "children", "", "children", "", "condition", "children", "", "kind", "name", "type", "value", "name", "type", "kind", "type", "mediaType", "modifier", "type", "type", "type", "type", "", "block", "children", "", "important", "property", "type", "value", "children", "", "children", "", "name", "type", "", "name", "type", "", "type", "value", "", "children", "", "type", "value", "", "type", "value", "", "type", "value", "name", "type", "", "type", "value", "", "type", "value", "", "name", "type", "name", "type", "type", "type", "prelude", "children", "", "children", "", "name", "type", "", "flags", "matcher", "name", "name", "type", "type", "value", "type", "type", "type", "type", "path", "references",)]
                        value_14 = _Vector(value_13, 229)
                        local_t2p_l44893_af186b9e04_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l44893_af186b9e04_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = [_Cell(item) for item in (-1.0, 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 6.0, 6.0, 6.0, 10.0, 11.0, 12.0, 13.0, 14.0, 14.0, 13.0, 17.0, 17.0, 13.0, 20.0, 20.0, 13.0, 23.0, 24.0, 25.0, 25.0, 24.0, 28.0, 28.0, 24.0, 31.0, 31.0, 23.0, 23.0, 13.0, 36.0, 36.0, 13.0, 39.0, 39.0, 13.0, 42.0, 42.0, 12.0, 12.0, 10.0, 4.0, 3.0, 49.0, 50.0, 51.0, 52.0, 53.0, 53.0, 53.0, 51.0, 49.0, 3.0, 2.0, 60.0, 61.0, 62.0, 63.0, 64.0, 65.0, 66.0, 66.0, 66.0, 66.0, 70.0, 71.0, 72.0, 73.0, 74.0, 74.0, 73.0, 77.0, 77.0, 73.0, 80.0, 80.0, 73.0, 83.0, 84.0, 85.0, 85.0, 84.0, 88.0, 88.0, 84.0, 91.0, 91.0, 83.0, 83.0, 73.0, 96.0, 96.0, 73.0, 99.0, 99.0, 73.0, 102.0, 102.0, 72.0, 72.0, 70.0, 64.0, 63.0, 109.0, 110.0, 111.0, 112.0, 113.0, 113.0, 113.0, 112.0, 117.0, 118.0, 119.0, 120.0, 121.0, 122.0, 123.0, 123.0, 123.0, 126.0, 126.0, 123.0, 123.0, 121.0, 119.0, 117.0, 117.0, 111.0, 109.0, 63.0, 61.0, 60.0, 60.0, 140.0, 141.0, 142.0, 143.0, 144.0, 145.0, 146.0, 147.0, 147.0, 147.0, 147.0, 151.0, 151.0, 145.0, 145.0, 144.0, 144.0, 144.0, 142.0, 140.0, 60.0, 2.0, 162.0, 163.0, 164.0, 165.0, 165.0, 165.0, 165.0, 169.0, 170.0, 171.0, 172.0, 173.0, 173.0, 172.0, 176.0, 176.0, 172.0, 179.0, 179.0, 172.0, 182.0, 183.0, 184.0, 184.0, 183.0, 187.0, 187.0, 183.0, 190.0, 190.0, 182.0, 182.0, 172.0, 195.0, 195.0, 172.0, 198.0, 198.0, 172.0, 201.0, 201.0, 171.0, 171.0, 169.0, 163.0, 162.0, 208.0, 209.0, 210.0, 211.0, 212.0, 212.0, 211.0, 215.0, 215.0, 215.0, 218.0, 218.0, 215.0, 215.0, 210.0, 208.0, 162.0, 1.0, 0.0, 0.0,)]
                        value_20 = _Vector(value_19, 229)
                        local_t2p_l44894_7105ffd4fa_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l44894_7105ffd4fa_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssData_421____71a1657a49(state, value_6, value_12, value_18, value_24)
                _roots.operands[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            return None
        except _Return as returned:
            return returned.value
