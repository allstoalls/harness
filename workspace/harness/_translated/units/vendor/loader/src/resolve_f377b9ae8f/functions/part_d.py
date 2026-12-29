# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed(state, local_t2p_l114_c1b047f1d0_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed, unit_50f65670d49d, unit_5f1acd6a945c, unit_8cf71d0a5c1d, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_3 as unit_50f65670d49d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_b397ea5dd3 as unit_8cf71d0a5c1d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed = True
    with state._heap.frame(state, (local_t2p_l114_c1b047f1d0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l114_c1b047f1d0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("default")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("fsPromises")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l115_7d3eede67d_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_8)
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
                        value_10 = local_t2p_l115_7d3eede67d_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "rename"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l116_1b5eaeac14_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_15)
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
                        value_17 = local_t2p_l115_7d3eede67d_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l116_1b5eaeac14_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l117_eddef7ff3e_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_21)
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
                    value_23 = local_t2p_l117_eddef7ff3e_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l115_7d3eede67d_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l116_1b5eaeac14_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l114_c1b047f1d0_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("temp_2258")
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_30, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l114_c1b047f1d0_0.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("filename_1842")
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_33, value_38], 2))
                            local_t2p_l118_0f6ac37989_39 = _roots.bind(_Cell(value_39))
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
                        value_41 = _roots.keep(local_t2p_l118_0f6ac37989_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_46)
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
                value_48 = local_t2p_l114_c1b047f1d0_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke(argument0):
                        return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12(state, _Cell(argument0))
                    def clone():
                        return value_50()
                    return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_49, value_52)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1(state, local_t2p_l121_e79894b9e9_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1 = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_829ee6d973(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_829ee6d973, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_829ee6d973), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_6)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc(state, local_t2p_l138_ca7e7b6362_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc = True
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l138_ca7e7b6362_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l138_ca7e7b6362_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("content_1860")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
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
                value_10 = local_t2p_l138_ca7e7b6362_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c(state, local_t2p_l161_56399994a4_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c, unit_46acd96066bc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c = True
    with state._heap.frame(state, (local_t2p_l161_56399994a4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l161_56399994a4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l161_56399994a4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:1842:1858:parameterInput")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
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
                value_10 = local_t2p_l161_56399994a4_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2(state, local_t2p_l175_9a4619eb6b_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2, unit_5f1acd6a945c, unit_8a72981b8541, unit_8cf71d0a5c1d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_6 as unit_8a72981b8541
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_b397ea5dd3 as unit_8cf71d0a5c1d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2 = True
    with state._heap.frame(state, (local_t2p_l175_9a4619eb6b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l175_9a4619eb6b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("default")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("url")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l176_e12fe5541c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_8)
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
                        value_10 = local_t2p_l176_e12fe5541c_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "pathToFileURL"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l177_6943ff4e80_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_15)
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
                        value_17 = local_t2p_l176_e12fe5541c_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l177_6943ff4e80_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l178_3fae759af4_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l178_3fae759af4_21)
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
                    value_23 = local_t2p_l178_3fae759af4_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l176_e12fe5541c_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l177_6943ff4e80_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("default")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("path")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_30, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l179_3f91bb9e57_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_33)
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
                                    value_35 = local_t2p_l179_3f91bb9e57_33
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = "join"
                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_36, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    local_t2p_l180_1b5db7117d_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_40)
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
                                    value_42 = local_t2p_l179_3f91bb9e57_33
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l180_1b5db7117d_40
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_43, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l181_d33c509333_46 = value_46
                                    _roots.scopes[-1].append(local_t2p_l181_d33c509333_46)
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
                                value_48 = local_t2p_l181_d33c509333_46
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l179_3f91bb9e57_33
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l180_1b5db7117d_40
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_54 = local_t2p_l175_9a4619eb6b_0.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell("dir_2794")
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_55, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = "resolve.mjs"
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _roots.keep(_Vector([value_58, value_61], 2))
                                        local_t2p_l182_cadb927072_62 = _roots.bind(_Cell(value_62))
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
                                    value_64 = _roots.keep(local_t2p_l182_cadb927072_62)
                                    value_65 = value_64
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_49, value_51, value_53, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = value_67
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _roots.keep(_Vector([value_69], 1))
                            local_t2p_l183_c8ce4b4dfb_70 = _roots.bind(_Cell(value_70))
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
                        value_72 = _roots.keep(local_t2p_l183_c8ce4b4dfb_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("href")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_80)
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
                value_82 = local_t2p_l175_9a4619eb6b_0.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                def value_84():
                    def invoke(argument0):
                        return unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826(state, _Cell(argument0))
                    def clone():
                        return value_84()
                    return _Function(unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826, invoke, clone, state._function_code(unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826), (state, ))
                value_85 = _roots.keep(value_84())
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_83, value_86)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c(state, local_t2p_l197_205f8a75d2_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c, unit_a28d0c353178, unit_fabee925a72d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c = True
    with state._heap.frame(state, (local_t2p_l197_205f8a75d2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("name_2905")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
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
                value_10 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713(state, local_t2p_l198_da5bf2b888_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713 = True
    with state._heap.frame(state, (local_t2p_l198_da5bf2b888_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l198_da5bf2b888_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l198_da5bf2b888_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:2904:2919:arrayPattern")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_11)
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
                value_13 = local_t2p_l198_da5bf2b888_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke(argument0):
                        return fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c(state, _Cell(argument0))
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6(state, local_t2p_l204_5d2babe075_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6 = True
    with state._heap.frame(state, (local_t2p_l204_5d2babe075_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l204_5d2babe075_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l204_5d2babe075_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_7, value_8)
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
                value_10 = local_t2p_l204_5d2babe075_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c(state, local_t2p_l210_0f00f135c2_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c, unit_8cb2786f2d0d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c = True
    with state._heap.frame(state, (local_t2p_l210_0f00f135c2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l210_0f00f135c2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("name_2905")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("name")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, value_4, value_5, value_6)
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
                value_8 = local_t2p_l210_0f00f135c2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("content_2911")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("content")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, value_10, value_11, value_12)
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
                value_14 = local_t2p_l210_0f00f135c2_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0):
                        return unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b, invoke, clone, state._function_code(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_18)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611(state, local_t2p_l218_d0778f7314_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611 = True
    with state._heap.frame(state, (local_t2p_l218_d0778f7314_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l218_d0778f7314_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_6)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0(state, local_t2p_l220_e44eb8cb0e_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0, unit_6054ff1ac67d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0 = True
    with state._heap.frame(state, (local_t2p_l220_e44eb8cb0e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l220_e44eb8cb0e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("dir_2794")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l220_e44eb8cb0e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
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
                value_10 = local_t2p_l220_e44eb8cb0e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324, invoke, clone, state._function_code(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8(state, local_t2p_l228_6a7fb1bc94_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8 = True
    with state._heap.frame(state, (local_t2p_l228_6a7fb1bc94_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l228_6a7fb1bc94_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l228_6a7fb1bc94_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:2739:2752:parameterInput")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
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
                value_10 = local_t2p_l228_6a7fb1bc94_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_3b7dd6596f(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_3b7dd6596f, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_3b7dd6596f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b = False
def fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b"
    global _linked_fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("RENAME_RETRIES")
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
