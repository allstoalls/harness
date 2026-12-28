# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9, unit_8cf71d0a5c1d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9:
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_b397ea5dd3 as unit_8cf71d0a5c1d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__55278d54d9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_______harness_draftmap_5fe3743e_20261227_9084d1a4bf.get()
                value_10 = _Cell(value_9)
                value_11 = _Vector([value_2, value_4, value_6, value_8, value_10], 5)
                local_t2p_l60_9f8a8b22eb_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l60_9f8a8b22eb_11
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726, unit_5f1acd6a945c, unit_d0dc761b53e7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_8 as unit_d0dc761b53e7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__cd2dd1c726 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("node:fs")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92(state)
                    def clone():
                        return value_3()
                    return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("default")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("node:fs/promises")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92(state)
                    def clone():
                        return value_10()
                    return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("default")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("node:path")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92(state)
                    def clone():
                        return value_17()
                    return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("default")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("node:timers/promises")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92(state)
                    def clone():
                        return value_24()
                    return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("default")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("node:url")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92(state)
                    def clone():
                        return value_31()
                    return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_module__84ccbdea92), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35], 5))
                local_t2p_l62_b3013a9588_36 = _roots.bind(_Cell(value_36))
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
                value_38 = local_t2p_l62_b3013a9588_36
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d(state, local_t2p_l79_e582939d8a_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_628a2ad700(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_628a2ad700, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_628a2ad700), (state, ))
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee(state, local_t2p_l81_ac80d6242e_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee = True
    with state._heap.frame(state, (local_t2p_l81_ac80d6242e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l81_ac80d6242e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l81_ac80d6242e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("error_2459")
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
                value_10 = local_t2p_l81_ac80d6242e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_86886a67e0(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_86886a67e0, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_86886a67e0), (state, ))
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e(state, local_t2p_l170_ee05324780_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e, unit_46acd96066bc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e = True
    with state._heap.frame(state, (local_t2p_l170_ee05324780_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l170_ee05324780_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("@t2:async:3211:3255:head")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l170_ee05324780_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_3, value_4, value_8)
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
                value_10 = local_t2p_l170_ee05324780_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60), (state, ))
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74(state, local_t2p_l188_42f5e9db0d_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74 = True
    with state._heap.frame(state, (local_t2p_l188_42f5e9db0d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l188_42f5e9db0d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l188_42f5e9db0d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_7, value_10)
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee(state, local_t2p_l197_205f8a75d2_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee, unit_5301c8d9a58b, unit_73e301235121, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_c as unit_5301c8d9a58b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee = True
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
                value_4 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:2904:2919:arrayPattern")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureGet_385650___af65731505(state, value_8, value_9)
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
                value_13 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke(argument0):
                        return unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218(state, _Cell(argument0))
                    def clone():
                        return value_15()
                    return _Function(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218, invoke, clone, state._function_code(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218), (state, ))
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

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5(state, local_t2p_l236_fe30b3e5b5_0) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5, unit_a28d0c353178, unit_bc0d81d1db26
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_4 as unit_bc0d81d1db26
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_0c39ec20c5 = True
    with state._heap.frame(state, (local_t2p_l236_fe30b3e5b5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l236_fe30b3e5b5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("resolve_3702")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l236_fe30b3e5b5_0.get()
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
                value_10 = local_t2p_l236_fe30b3e5b5_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4, invoke, clone, state._function_code(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4), (state, ))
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

_linked_fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d = False
def fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d"
    global _linked_fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_HELPER_FILE_048a785a0d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("HELPER_FILES")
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

_linked_fn_vendor_loader_src_resolve_ts__initializa_75d1c641da = False
def fn_vendor_loader_src_resolve_ts__initializa_75d1c641da(state) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts__initializa_75d1c641da"
    global _linked_fn_vendor_loader_src_resolve_ts__initializa_75d1c641da, unit_6054ff1ac67d
    if not _linked_fn_vendor_loader_src_resolve_ts__initializa_75d1c641da:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
        _linked_fn_vendor_loader_src_resolve_ts__initializa_75d1c641da = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts__initializa_3e147b1417(state)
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
