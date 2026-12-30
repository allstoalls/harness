# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_784268e456 = False
def fn_packages_client_ui_primitives_src_client_784268e456(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_784268e456"
    global _linked_fn_packages_client_ui_primitives_src_client_784268e456, unit_5f1acd6a945c, unit_fa6768f26563, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_784268e456:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_784268e456 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
            _stmt_stack.append([])
            try:
                value_4 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
            _stmt_stack.append([])
            try:
                value_7 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

_linked_fn_packages_client_ui_primitives_src_client_6915faecaa = False
def fn_packages_client_ui_primitives_src_client_6915faecaa(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_6915faecaa"
    global _linked_fn_packages_client_ui_primitives_src_client_6915faecaa, unit_5c580ef3b36b
    if not _linked_fn_packages_client_ui_primitives_src_client_6915faecaa:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import artwork_e34c5b91e6 as unit_5c580ef3b36b
        _linked_fn_packages_client_ui_primitives_src_client_6915faecaa = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_faeadcb6fa.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9e6d3bd4ac = False
def fn_packages_client_ui_primitives_src_client_9e6d3bd4ac(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9e6d3bd4ac"
    global _linked_fn_packages_client_ui_primitives_src_client_9e6d3bd4ac, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_9e6d3bd4ac:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_9e6d3bd4ac = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_efbbe95b20.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_ba2d847954 = False
def fn_packages_client_ui_primitives_src_client_ba2d847954(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_ba2d847954"
    global _linked_fn_packages_client_ui_primitives_src_client_ba2d847954, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_ba2d847954:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_ba2d847954 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_abf595566a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_42f2af2f68 = False
def fn_packages_client_ui_primitives_src_client_42f2af2f68(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_42f2af2f68"
    global _linked_fn_packages_client_ui_primitives_src_client_42f2af2f68, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_42f2af2f68:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_42f2af2f68 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_c6bab1748e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_92a9828415 = False
def fn_packages_client_ui_primitives_src_client_92a9828415(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_92a9828415"
    global _linked_fn_packages_client_ui_primitives_src_client_92a9828415, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_92a9828415:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_92a9828415 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_21e0c67c88.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_f2c45f0575 = False
def fn_packages_client_ui_primitives_src_client_f2c45f0575(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f2c45f0575"
    global _linked_fn_packages_client_ui_primitives_src_client_f2c45f0575, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_f2c45f0575:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_f2c45f0575 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_4d45cb55a7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_91ee7d3682 = False
def fn_packages_client_ui_primitives_src_client_91ee7d3682(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_91ee7d3682"
    global _linked_fn_packages_client_ui_primitives_src_client_91ee7d3682, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_91ee7d3682:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_91ee7d3682 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_549d82c90b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_5ba2145f68 = False
def fn_packages_client_ui_primitives_src_client_5ba2145f68(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5ba2145f68"
    global _linked_fn_packages_client_ui_primitives_src_client_5ba2145f68, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_5ba2145f68:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_5ba2145f68 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_102a4ddd71.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_5b332e76f9 = False
def fn_packages_client_ui_primitives_src_client_5b332e76f9(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5b332e76f9"
    global _linked_fn_packages_client_ui_primitives_src_client_5b332e76f9, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_5b332e76f9:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_5b332e76f9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_9e619f2161.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_f245221c61 = False
def fn_packages_client_ui_primitives_src_client_f245221c61(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_f245221c61"
    global _linked_fn_packages_client_ui_primitives_src_client_f245221c61, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_f245221c61:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_f245221c61 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_1d2e335f57.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_54969e7d08 = False
def fn_packages_client_ui_primitives_src_client_54969e7d08(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_54969e7d08"
    global _linked_fn_packages_client_ui_primitives_src_client_54969e7d08, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_54969e7d08:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_54969e7d08 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_7dd7029a24.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_1194bc17a1 = False
def fn_packages_client_ui_primitives_src_client_1194bc17a1(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1194bc17a1"
    global _linked_fn_packages_client_ui_primitives_src_client_1194bc17a1, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_1194bc17a1:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_1194bc17a1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_55093bedb8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_e21f1db4a5 = False
def fn_packages_client_ui_primitives_src_client_e21f1db4a5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e21f1db4a5"
    global _linked_fn_packages_client_ui_primitives_src_client_e21f1db4a5, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_e21f1db4a5:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_e21f1db4a5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_8d55a7aaee.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_04461b4072 = False
def fn_packages_client_ui_primitives_src_client_04461b4072(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_04461b4072"
    global _linked_fn_packages_client_ui_primitives_src_client_04461b4072, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_04461b4072:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_04461b4072 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_0c90c1bfe1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_0b930b038e = False
def fn_packages_client_ui_primitives_src_client_0b930b038e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0b930b038e"
    global _linked_fn_packages_client_ui_primitives_src_client_0b930b038e, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_0b930b038e:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_0b930b038e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_1871aa9126.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_0ad8427137 = False
def fn_packages_client_ui_primitives_src_client_0ad8427137(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0ad8427137"
    global _linked_fn_packages_client_ui_primitives_src_client_0ad8427137, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_0ad8427137:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_0ad8427137 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_a5f5041cbb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_b957814a2c = False
def fn_packages_client_ui_primitives_src_client_b957814a2c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b957814a2c"
    global _linked_fn_packages_client_ui_primitives_src_client_b957814a2c, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_b957814a2c:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_b957814a2c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_d30653d6eb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_d206c41047 = False
def fn_packages_client_ui_primitives_src_client_d206c41047(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d206c41047"
    global _linked_fn_packages_client_ui_primitives_src_client_d206c41047, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_d206c41047:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_d206c41047 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_d1afca9a22.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_527e8bb66a = False
def fn_packages_client_ui_primitives_src_client_527e8bb66a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_527e8bb66a"
    global _linked_fn_packages_client_ui_primitives_src_client_527e8bb66a, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_527e8bb66a:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_527e8bb66a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_de984005e2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_4166457a8b = False
def fn_packages_client_ui_primitives_src_client_4166457a8b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4166457a8b"
    global _linked_fn_packages_client_ui_primitives_src_client_4166457a8b, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_4166457a8b:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_4166457a8b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_76dc3bf7d7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_1a58736c8c = False
def fn_packages_client_ui_primitives_src_client_1a58736c8c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1a58736c8c"
    global _linked_fn_packages_client_ui_primitives_src_client_1a58736c8c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1a58736c8c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1a58736c8c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("SHIELD_OUTLINE_PATH")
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

_linked_fn_packages_client_ui_primitives_src_client_b3dfe11229 = False
def fn_packages_client_ui_primitives_src_client_b3dfe11229(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b3dfe11229"
    global _linked_fn_packages_client_ui_primitives_src_client_b3dfe11229, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_b3dfe11229:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_b3dfe11229 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconNewChatOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_8cb49d9d25 = False
def fn_packages_client_ui_primitives_src_client_8cb49d9d25(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8cb49d9d25"
    global _linked_fn_packages_client_ui_primitives_src_client_8cb49d9d25, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_8cb49d9d25:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_8cb49d9d25 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconPanelLeftOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_a608ea17e0 = False
def fn_packages_client_ui_primitives_src_client_a608ea17e0(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a608ea17e0"
    global _linked_fn_packages_client_ui_primitives_src_client_a608ea17e0, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_a608ea17e0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_a608ea17e0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconEllipsisOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_3a186c8eb5 = False
def fn_packages_client_ui_primitives_src_client_3a186c8eb5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3a186c8eb5"
    global _linked_fn_packages_client_ui_primitives_src_client_3a186c8eb5, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_3a186c8eb5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_3a186c8eb5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconBranchOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_51c1bd578f = False
def fn_packages_client_ui_primitives_src_client_51c1bd578f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_51c1bd578f"
    global _linked_fn_packages_client_ui_primitives_src_client_51c1bd578f, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_51c1bd578f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_51c1bd578f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconPaperclipOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_0c3a0eff0d = False
def fn_packages_client_ui_primitives_src_client_0c3a0eff0d(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_0c3a0eff0d"
    global _linked_fn_packages_client_ui_primitives_src_client_0c3a0eff0d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_0c3a0eff0d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_0c3a0eff0d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconPlayOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_fc24da653c = False
def fn_packages_client_ui_primitives_src_client_fc24da653c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_fc24da653c"
    global _linked_fn_packages_client_ui_primitives_src_client_fc24da653c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_fc24da653c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_fc24da653c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconSpeakerOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_9106673873 = False
def fn_packages_client_ui_primitives_src_client_9106673873(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9106673873"
    global _linked_fn_packages_client_ui_primitives_src_client_9106673873, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_9106673873:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_9106673873 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconProjectAddOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_a142aabadc = False
def fn_packages_client_ui_primitives_src_client_a142aabadc(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a142aabadc"
    global _linked_fn_packages_client_ui_primitives_src_client_a142aabadc, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_a142aabadc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_a142aabadc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconFolderOpenMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_c131ca6334 = False
def fn_packages_client_ui_primitives_src_client_c131ca6334(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c131ca6334"
    global _linked_fn_packages_client_ui_primitives_src_client_c131ca6334, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_c131ca6334:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_c131ca6334 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconDatabaseOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_2c63059257 = False
def fn_packages_client_ui_primitives_src_client_2c63059257(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2c63059257"
    global _linked_fn_packages_client_ui_primitives_src_client_2c63059257, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_2c63059257:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_2c63059257 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconSendOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_d5c877ab9b = False
def fn_packages_client_ui_primitives_src_client_d5c877ab9b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d5c877ab9b"
    global _linked_fn_packages_client_ui_primitives_src_client_d5c877ab9b, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_d5c877ab9b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_d5c877ab9b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconShieldOutlineRegular")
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

_linked_fn_packages_client_ui_primitives_src_client_445f8e7ab3 = False
def fn_packages_client_ui_primitives_src_client_445f8e7ab3(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_445f8e7ab3"
    global _linked_fn_packages_client_ui_primitives_src_client_445f8e7ab3, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_445f8e7ab3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_445f8e7ab3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("IconScreenshotOutlineMedium")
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

_linked_fn_packages_client_ui_primitives_src_client_d3b83edc42 = False
def fn_packages_client_ui_primitives_src_client_d3b83edc42(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d3b83edc42"
    global _linked_fn_packages_client_ui_primitives_src_client_d3b83edc42, unit_0948e71edefb
    if not _linked_fn_packages_client_ui_primitives_src_client_d3b83edc42:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_4 as unit_0948e71edefb
        _linked_fn_packages_client_ui_primitives_src_client_d3b83edc42 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0948e71edefb.fn_packages_client_ui_primitives_src_client_ebc802838d(state)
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

_linked_fn_packages_client_ui_primitives_src_client_4c2eeb2810 = False
def fn_packages_client_ui_primitives_src_client_4c2eeb2810(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4c2eeb2810"
    global _linked_fn_packages_client_ui_primitives_src_client_4c2eeb2810, unit_f480ebba927c
    if not _linked_fn_packages_client_ui_primitives_src_client_4c2eeb2810:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_7 as unit_f480ebba927c
        _linked_fn_packages_client_ui_primitives_src_client_4c2eeb2810 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f480ebba927c.fn_packages_client_ui_primitives_src_client_690f2e4a7b(state)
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

_linked_fn_packages_client_ui_primitives_src_client_cf2864f352 = False
def fn_packages_client_ui_primitives_src_client_cf2864f352(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_cf2864f352"
    global _linked_fn_packages_client_ui_primitives_src_client_cf2864f352, unit_ee4fbccb8fe4
    if not _linked_fn_packages_client_ui_primitives_src_client_cf2864f352:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_d as unit_ee4fbccb8fe4
        _linked_fn_packages_client_ui_primitives_src_client_cf2864f352 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ee4fbccb8fe4.fn_packages_client_ui_primitives_src_client_bbf3030b96(state)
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

_linked_fn_packages_client_ui_primitives_src_client_74e76cd5ea = False
def fn_packages_client_ui_primitives_src_client_74e76cd5ea(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_74e76cd5ea"
    global _linked_fn_packages_client_ui_primitives_src_client_74e76cd5ea, unit_5b85ea459f14
    if not _linked_fn_packages_client_ui_primitives_src_client_74e76cd5ea:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_b as unit_5b85ea459f14
        _linked_fn_packages_client_ui_primitives_src_client_74e76cd5ea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5b85ea459f14.fn_packages_client_ui_primitives_src_client_484ced61ea(state)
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

_linked_fn_packages_client_ui_primitives_src_client_b6e13754a5 = False
def fn_packages_client_ui_primitives_src_client_b6e13754a5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b6e13754a5"
    global _linked_fn_packages_client_ui_primitives_src_client_b6e13754a5, unit_1c46d888cf69
    if not _linked_fn_packages_client_ui_primitives_src_client_b6e13754a5:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_a as unit_1c46d888cf69
        _linked_fn_packages_client_ui_primitives_src_client_b6e13754a5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_1c46d888cf69.fn_packages_client_ui_primitives_src_client_ae90f0d7e5(state)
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

_linked_fn_packages_client_ui_primitives_src_client_368a4c06ae = False
def fn_packages_client_ui_primitives_src_client_368a4c06ae(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_368a4c06ae"
    global _linked_fn_packages_client_ui_primitives_src_client_368a4c06ae, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_368a4c06ae:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_368a4c06ae = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_cf1180a4f8(state)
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

_linked_fn_packages_client_ui_primitives_src_client_4be4454029 = False
def fn_packages_client_ui_primitives_src_client_4be4454029(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4be4454029"
    global _linked_fn_packages_client_ui_primitives_src_client_4be4454029, unit_1c46d888cf69
    if not _linked_fn_packages_client_ui_primitives_src_client_4be4454029:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_a as unit_1c46d888cf69
        _linked_fn_packages_client_ui_primitives_src_client_4be4454029 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_1c46d888cf69.fn_packages_client_ui_primitives_src_client_2cfeb59caf(state)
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

_linked_fn_packages_client_ui_primitives_src_client_dfad6ed7b6 = False
def fn_packages_client_ui_primitives_src_client_dfad6ed7b6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_dfad6ed7b6"
    global _linked_fn_packages_client_ui_primitives_src_client_dfad6ed7b6, unit_ee4fbccb8fe4
    if not _linked_fn_packages_client_ui_primitives_src_client_dfad6ed7b6:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_d as unit_ee4fbccb8fe4
        _linked_fn_packages_client_ui_primitives_src_client_dfad6ed7b6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ee4fbccb8fe4.fn_packages_client_ui_primitives_src_client_cdf2b5f938(state)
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

_linked_fn_packages_client_ui_primitives_src_client_c9a0cdad22 = False
def fn_packages_client_ui_primitives_src_client_c9a0cdad22(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_c9a0cdad22"
    global _linked_fn_packages_client_ui_primitives_src_client_c9a0cdad22, unit_9535f770e89c
    if not _linked_fn_packages_client_ui_primitives_src_client_c9a0cdad22:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_2 as unit_9535f770e89c
        _linked_fn_packages_client_ui_primitives_src_client_c9a0cdad22 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9535f770e89c.fn_packages_client_ui_primitives_src_client_79512b2505(state)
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

_linked_fn_packages_client_ui_primitives_src_client_e72922a4b6 = False
def fn_packages_client_ui_primitives_src_client_e72922a4b6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e72922a4b6"
    global _linked_fn_packages_client_ui_primitives_src_client_e72922a4b6, unit_e45dc55aee0a
    if not _linked_fn_packages_client_ui_primitives_src_client_e72922a4b6:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_1 as unit_e45dc55aee0a
        _linked_fn_packages_client_ui_primitives_src_client_e72922a4b6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e45dc55aee0a.fn_packages_client_ui_primitives_src_client_94db318b97(state)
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

_linked_fn_packages_client_ui_primitives_src_client_30833d8b42 = False
def fn_packages_client_ui_primitives_src_client_30833d8b42(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_30833d8b42"
    global _linked_fn_packages_client_ui_primitives_src_client_30833d8b42, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_30833d8b42:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_30833d8b42 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_2f8077289a(state)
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

_linked_fn_packages_client_ui_primitives_src_client_3a08355a7c = False
def fn_packages_client_ui_primitives_src_client_3a08355a7c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3a08355a7c"
    global _linked_fn_packages_client_ui_primitives_src_client_3a08355a7c, unit_5664c150485b
    if not _linked_fn_packages_client_ui_primitives_src_client_3a08355a7c:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_0 as unit_5664c150485b
        _linked_fn_packages_client_ui_primitives_src_client_3a08355a7c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5664c150485b.fn_packages_client_ui_primitives_src_client_c3bdf06b7a(state)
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

_linked_fn_packages_client_ui_primitives_src_client_34c7570f37 = False
def fn_packages_client_ui_primitives_src_client_34c7570f37(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_34c7570f37"
    global _linked_fn_packages_client_ui_primitives_src_client_34c7570f37, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_34c7570f37:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_34c7570f37 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_f522159bca(state)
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

_linked_fn_packages_client_ui_primitives_src_client_30fc9e90c6 = False
def fn_packages_client_ui_primitives_src_client_30fc9e90c6(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_30fc9e90c6"
    global _linked_fn_packages_client_ui_primitives_src_client_30fc9e90c6, unit_f266a6039d3a
    if not _linked_fn_packages_client_ui_primitives_src_client_30fc9e90c6:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_9 as unit_f266a6039d3a
        _linked_fn_packages_client_ui_primitives_src_client_30fc9e90c6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f266a6039d3a.fn_packages_client_ui_primitives_src_client_c563b7f162(state)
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

_linked_fn_packages_client_ui_primitives_src_client_e2864b0eba = False
def fn_packages_client_ui_primitives_src_client_e2864b0eba(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e2864b0eba"
    global _linked_fn_packages_client_ui_primitives_src_client_e2864b0eba, unit_e4775c2942e2
    if not _linked_fn_packages_client_ui_primitives_src_client_e2864b0eba:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_e as unit_e4775c2942e2
        _linked_fn_packages_client_ui_primitives_src_client_e2864b0eba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e4775c2942e2.fn_packages_client_ui_primitives_src_client_9b69a7534a(state)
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

_linked_fn_packages_client_ui_primitives_src_client_2ecf8efedb = False
def fn_packages_client_ui_primitives_src_client_2ecf8efedb(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2ecf8efedb"
    global _linked_fn_packages_client_ui_primitives_src_client_2ecf8efedb, unit_f6c41888e28d
    if not _linked_fn_packages_client_ui_primitives_src_client_2ecf8efedb:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_5 as unit_f6c41888e28d
        _linked_fn_packages_client_ui_primitives_src_client_2ecf8efedb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f6c41888e28d.fn_packages_client_ui_primitives_src_client_52d1336808(state)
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

_linked_fn_packages_client_ui_primitives_src_client_9cbbfd9f3f = False
def fn_packages_client_ui_primitives_src_client_9cbbfd9f3f(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9cbbfd9f3f"
    global _linked_fn_packages_client_ui_primitives_src_client_9cbbfd9f3f, unit_081b22046b3f
    if not _linked_fn_packages_client_ui_primitives_src_client_9cbbfd9f3f:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_8 as unit_081b22046b3f
        _linked_fn_packages_client_ui_primitives_src_client_9cbbfd9f3f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_081b22046b3f.fn_packages_client_ui_primitives_src_client_ae401f9601(state)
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

_linked_fn_packages_client_ui_primitives_src_client_e23d613134 = False
def fn_packages_client_ui_primitives_src_client_e23d613134(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e23d613134"
    global _linked_fn_packages_client_ui_primitives_src_client_e23d613134, unit_9b6ba05ace08
    if not _linked_fn_packages_client_ui_primitives_src_client_e23d613134:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons.index_6819f4bf6b.functions import part_c as unit_9b6ba05ace08
        _linked_fn_packages_client_ui_primitives_src_client_e23d613134 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9b6ba05ace08.fn_packages_client_ui_primitives_src_client_37dd34c4e7(state)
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
