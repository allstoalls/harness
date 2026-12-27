# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_vendor_cordis_src_index_ts_t2p_module_bo_c6b99e5085(state) -> None:
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_bo_c6b99e5085"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2 = False
def fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2, unit_129ce135bd01, unit_14789ed3641d, unit_276400ce220d, unit_2e5ff991553d, unit_5b13a77dc822, unit_adc6ddd27694, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2:
        from harness._translated.units.vendor.cordis.src import service_63c5c67b13 as unit_129ce135bd01
        from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
                value_12 = _Cell(value_11)
                value_13 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                value_14 = _Cell(value_13)
                value_15 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14], 7)
                local_t2p_l1_135d58562b_15 = _roots.bind(_Cell(value_15))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l1_135d58562b_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_index_ts_t2p_module_ev_2172d9cebb = False
def fn_vendor_cordis_src_index_ts_t2p_module_ev_2172d9cebb(state) -> None:
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_ev_2172d9cebb"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_ev_2172d9cebb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_ev_2172d9cebb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_ev_2172d9cebb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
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
                value_4 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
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
                value_7 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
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

_linked_fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05 = False
def fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3(state)
                    def clone():
                        return value_1()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13(state)
                    def clone():
                        return value_11()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb(state)
                    def clone():
                        return value_16()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3(state)
                    def clone():
                        return value_21()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436(state)
                    def clone():
                        return value_26()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19(state)
                    def clone():
                        return value_31()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35], 7))
                local_t2p_l2_2f5406a576_36 = _roots.bind(_Cell(value_36))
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
                value_38 = local_t2p_l2_2f5406a576_36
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

def fn_vendor_cordis_src_index_ts_t2p_module_im_55ac285659(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_im_55ac285659"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3 = False
def fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3:
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_eb92e978e3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2 = False
def fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2, unit_2e5ff991553d
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_0fe9af5ad2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13 = False
def fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_f3d64f7b13 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb = False
def fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_da534f69eb = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3 = False
def fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3, unit_14789ed3641d
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3:
        from harness._translated.units.vendor.cordis.src import registry_40afbe69bf as unit_14789ed3641d
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_6703a250a3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_registry_ts_t2p_module_8ac6f7519d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436 = False
def fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436, unit_129ce135bd01
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436:
        from harness._translated.units.vendor.cordis.src import service_63c5c67b13 as unit_129ce135bd01
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_66f41d3436 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19 = False
def fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_439a781b19 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_vendor_cordis_src_index_ts_t2p_module_re_96870f1777(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_96870f1777"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_index_ts__initializati_355760d2dc = False
def fn_vendor_cordis_src_index_ts__initializati_355760d2dc(state) -> None:
    "Generated function: fn_vendor_cordis_src_index_ts__initializati_355760d2dc"
    global _linked_fn_vendor_cordis_src_index_ts__initializati_355760d2dc, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_index_ts__initializati_355760d2dc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_index_ts__initializati_355760d2dc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2(state)
                    def clone():
                        return value_3()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_de_9bc7079ed2), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_bo_c6b99e5085(state)
                    def clone():
                        return value_6()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_bo_c6b99e5085, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_bo_c6b99e5085), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05(state)
                    def clone():
                        return value_12()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_ex_32535dea05), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_vendor_cordis_src_index_ts_t2p_module_im_55ac285659(state)
                    def clone():
                        return value_15()
                    return _Function(fn_vendor_cordis_src_index_ts_t2p_module_im_55ac285659, invoke, clone, state._function_code(fn_vendor_cordis_src_index_ts_t2p_module_im_55ac285659), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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
                value_19 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/index.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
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

_linked_fn_vendor_cordis_src_index_ts_t2p_module_re_83ba319fd2 = False
def fn_vendor_cordis_src_index_ts_t2p_module_re_83ba319fd2(state):
    "Generated function: fn_vendor_cordis_src_index_ts_t2p_module_re_83ba319fd2"
    global _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_83ba319fd2, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_83ba319fd2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_index_ts_t2p_module_re_83ba319fd2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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

def fn_vendor_cordis_src_index_ts__initializati_5546366f00(state) -> None:
    "Generated function: fn_vendor_cordis_src_index_ts__initializati_5546366f00"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_vendor_cordis_src_index_ts__initializati_355760d2dc(state)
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
