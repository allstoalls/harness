# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b(state, local_t2p_l122_6062ad4e09_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b, unit_09df672743ae, unit_8bf36bae8f24, unit_a28d0c353178, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l122_6062ad4e09_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_11)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l122_6062ad4e09_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2(state, local_t2p_l173_06567c6827_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2, unit_083d643c8e34, unit_1a4b5fcdef93, unit_8bf36bae8f24, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2:
        from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_5 as unit_1a4b5fcdef93
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2 = True
    with state._heap.frame(state, (local_t2p_l173_06567c6827_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l173_06567c6827_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l173_06567c6827_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("helperUrl_3136")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_083d643c8e34.fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4(state, value_8, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_15)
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
                value_17 = local_t2p_l173_06567c6827_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19():
                    def invoke(argument0):
                        return unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658(state, _Cell(argument0))
                    def clone():
                        return value_19()
                    return _Function(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658, invoke, clone, state._function_code(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_21)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2(state, local_t2p_l184_b59a86a168_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2, unit_09df672743ae, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2 = True
    with state._heap.frame(state, (local_t2p_l184_b59a86a168_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l184_b59a86a168_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_6, value_7)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e(state, local_t2p_l244_a1c0e986e2_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e, unit_8bf36bae8f24, unit_8cb2786f2d0d, unit_a28d0c353178, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e = True
    with state._heap.frame(state, (local_t2p_l244_a1c0e986e2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l244_a1c0e986e2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l244_a1c0e986e2_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_11)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l244_a1c0e986e2_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7, invoke, clone, state._function_code(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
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
