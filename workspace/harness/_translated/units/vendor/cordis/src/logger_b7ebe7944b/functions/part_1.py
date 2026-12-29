# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916, unit_cf188636877f
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916 = True
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l108_d9cd7b3475_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l105_94afa48e74_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l106_ce297db04e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_fn_1595__b4779f8d3d(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b = False
def fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b, unit_360b8c955253, unit_4d89f1d7a209
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b = True
    with state._heap.frame(state, (local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l159_6525af1b89_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l160_dba3228c45_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l161_56399994a4_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l161_56399994a4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908(state, value_5, value_7, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8 = False
def fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_9787bca4b8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_logger_ts_LoggerServic_271afdca43.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_logger_ts__initializat_f75a3155d8 = False
def fn_vendor_cordis_src_logger_ts__initializat_f75a3155d8(state) -> None:
    "Generated function: fn_vendor_cordis_src_logger_ts__initializat_f75a3155d8"
    global _linked_fn_vendor_cordis_src_logger_ts__initializat_f75a3155d8, unit_276400ce220d, unit_5277b7643e3c, unit_5f1acd6a945c, unit_8072cb8ae5db, unit_d8d0bbb06088, unit_fa6768f26563, unit_ffc8b0d74469
    if not _linked_fn_vendor_cordis_src_logger_ts__initializat_f75a3155d8:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_e as unit_5277b7643e3c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_f as unit_ffc8b0d74469
        _linked_fn_vendor_cordis_src_logger_ts__initializat_f75a3155d8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4(state)
                    def clone():
                        return value_3()
                    return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff(state)
                    def clone():
                        return value_6()
                    return _Function(unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff, invoke, clone, state._function_code(unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff), (state, ))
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
                value_10 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440(state)
                    def clone():
                        return value_12()
                    return _Function(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440, invoke, clone, state._function_code(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2(state)
                    def clone():
                        return value_15()
                    return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2), (state, ))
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
                value_19 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/logger.ts")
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_e29331dd28 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_r_e29331dd28(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_r_e29331dd28"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_e29331dd28, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_e29331dd28:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_r_e29331dd28 = True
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
