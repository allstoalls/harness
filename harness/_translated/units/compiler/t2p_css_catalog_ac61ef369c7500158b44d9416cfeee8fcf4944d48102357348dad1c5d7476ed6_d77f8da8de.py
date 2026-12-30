# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_catalog_ac61ef369c7500158b44d941_47138ee8bb = False
def fn_t2p_css_catalog_ac61ef369c7500158b44d941_47138ee8bb(state):
    "Generated function: fn_t2p_css_catalog_ac61ef369c7500158b44d941_47138ee8bb"
    global _linked_fn_t2p_css_catalog_ac61ef369c7500158b44d941_47138ee8bb, unit_0e067794d24b, unit_4a809d3ea37d, unit_4fe937ca149f, unit_7bb36f69e55e, unit_e36af01aad83
    if not _linked_fn_t2p_css_catalog_ac61ef369c7500158b44d941_47138ee8bb:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from harness._translated.units.apps.desktop.renderer import welcome_123e06b2a3 as unit_4a809d3ea37d
        from harness._translated.units.apps.desktop.renderer.assets import window_material_ff0282ae0a as unit_4fe937ca149f
        from harness._translated.units.apps.desktop.lib.welcome import brand_font_43e20fba98 as unit_7bb36f69e55e
        from harness._translated.units.apps.desktop.lib.welcome import welcome_310787bf8a as unit_e36af01aad83
        _linked_fn_t2p_css_catalog_ac61ef369c7500158b44d941_47138ee8bb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7bb36f69e55e.fn_t2p_css_data_8d88ea2ee21320252b43e262965_9ebb2a60f7(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_e36af01aad83.fn_t2p_css_data_3f444ee1079569fda6f815d0b01_0b4cae41fc(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_4fe937ca149f.fn_t2p_css_data_d3b14eb27ade2454d674704973f_59d8a66675(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4a809d3ea37d.fn_t2p_css_data_ff50602828562c2fb34172998bd_61b630c387(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _roots.keep(_Vector([value_2, value_4, value_6, value_8], 4))
                local_t2p_l37418_a194774ec2_9 = _roots.bind(_Cell(value_9))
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
            try:
                value_11 = _Cell("/sources/deepseek-harness/apps/desktop/lib/welcome/brand-font.css")
                value_12 = _Cell("/sources/deepseek-harness/apps/desktop/lib/welcome/welcome.css")
                value_13 = _Cell("/sources/deepseek-harness/apps/desktop/renderer/welcome.css")
                value_14 = _Vector([value_11, value_12, value_13], 3)
                local_t2p_l37419_b256abb0ab_14 = _roots.bind(_Cell(value_14))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _roots.keep(local_t2p_l37418_a194774ec2_9)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _roots.keep(local_t2p_l37419_b256abb0ab_14)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssCatalog_1025____b272e0f104(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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
