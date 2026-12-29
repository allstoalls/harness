# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4, unit_129ce135bd01, unit_5b13a77dc822, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4:
        from harness._translated.units.vendor.cordis.src import service_63c5c67b13 as unit_129ce135bd01
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                value_6 = _Cell(value_5)
                value_7 = _Vector([value_2, value_4, value_6], 3)
                local_t2p_l31_c45a39a612_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l31_c45a39a612_7
                _roots.operands[0].append(value_9)
                return value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2 = False
def fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2, unit_218395ffc2aa, unit_5f1acd6a945c, unit_e95ef6fe38c5
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_b as unit_e95ef6fe38c5
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860(state)
                    def clone():
                        return value_3()
                    return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("hyphenate")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860(state)
                    def clone():
                        return value_10()
                    return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Service")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./service.ts")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4(state)
                    def clone():
                        return value_17()
                    return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("createCallable")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571(state)
                    def clone():
                        return value_24()
                    return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("joinPrototype")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571(state)
                    def clone():
                        return value_31()
                    return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("symbols")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./utils.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571(state)
                    def clone():
                        return value_38()
                    return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42], 6))
                local_t2p_l33_2273933e52_43 = _roots.bind(_Cell(value_43))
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
                value_45 = local_t2p_l33_2273933e52_43
                _roots.operands[0].append(value_45)
                return value_45
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f = False
def fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, local_t2p_l284_dfa7d30a39_3, local_t2p_l285_2425caa580_4, local_t2p_l286_8dc26dbca8_5, local_t2p_l287_01dde00aec_6):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f, unit_4d89f1d7a209, unit_ebcdcb486816
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_2 as unit_ebcdcb486816
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f = True
    with state._heap.frame(state, (local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, local_t2p_l284_dfa7d30a39_3, local_t2p_l285_2425caa580_4, local_t2p_l286_8dc26dbca8_5, local_t2p_l287_01dde00aec_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l281_864fd093f5_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l282_eccd916f33_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l283_a60f7df81f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l287_01dde00aec_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l284_dfa7d30a39_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l285_2425caa580_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l287_01dde00aec_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_fn_4983__b59f043cf2(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b = False
def fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b(state, local_t2p_l424_7b20a309d4_0, local_t2p_l425_ecf64a3b95_1, local_t2p_l426_7af04a8f4d_2, local_t2p_l427_7597dba74e_3, local_t2p_l428_bb839307d8_4, local_t2p_l429_566fb868c4_5, local_t2p_l430_688a88d892_6):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b, unit_218395ffc2aa
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b = True
    with state._heap.frame(state, (local_t2p_l424_7b20a309d4_0, local_t2p_l425_ecf64a3b95_1, local_t2p_l426_7af04a8f4d_2, local_t2p_l427_7597dba74e_3, local_t2p_l428_bb839307d8_4, local_t2p_l429_566fb868c4_5, local_t2p_l430_688a88d892_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l424_7b20a309d4_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l425_ecf64a3b95_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l426_7af04a8f4d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l430_688a88d892_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l427_7597dba74e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l428_bb839307d8_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_fn_7768__e787b0bf02(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5(state, local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5, unit_360b8c955253, unit_4d89f1d7a209
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5 = True
    with state._heap.frame(state, (local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l438_aa2616c465_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l439_3c123da189_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l440_8d797c0d3a_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b = False
def fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b, unit_276400ce220d
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b:
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        _linked_fn_vendor_cordis_src_logger_ts_t2p_export_v_988238410b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30 = False
def fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30(state) -> None:
    "Generated function: fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30"
    global _linked_fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30, unit_f5cfba8240aa
    if not _linked_fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_1 as unit_f5cfba8240aa
        _linked_fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts__initializat_f75a3155d8(state)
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
