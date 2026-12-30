# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l31_c45a39a612_7 = _Cell(value_7)
        value_9 = local_t2p_l31_c45a39a612_7
        return value_9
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
    try:
        def value_1():
            def invoke():
                return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860(state)
            def clone():
                return value_1()
            return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "defineProperty", "@deepseek-ai/cosmokit", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860(state)
            def clone():
                return value_5()
            return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_module_r_2e90338860), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "hyphenate", "@deepseek-ai/cosmokit", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4(state)
            def clone():
                return value_9()
            return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_697a16d3e4), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Service", "./service.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571(state)
            def clone():
                return value_13()
            return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "createCallable", "./utils.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571(state)
            def clone():
                return value_17()
            return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "joinPrototype", "./utils.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571(state)
            def clone():
                return value_21()
            return _Function(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571, invoke, clone, state._function_code(unit_e95ef6fe38c5.fn_vendor_cordis_src_logger_ts_t2p_module_r_8b2d9db571), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "symbols", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24], 6)
        local_t2p_l33_2273933e52_25 = _Cell(value_25)
        value_27 = local_t2p_l33_2273933e52_25
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f = False
def fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, local_t2p_l284_dfa7d30a39_3, local_t2p_l285_2425caa580_4, local_t2p_l286_8dc26dbca8_5, local_t2p_l287_01dde00aec_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f"
    if not _by_value:
        local_t2p_l281_864fd093f5_0 = local_t2p_l281_864fd093f5_0._value if not local_t2p_l281_864fd093f5_0._state else local_t2p_l281_864fd093f5_0.get()
        local_t2p_l282_eccd916f33_1 = local_t2p_l282_eccd916f33_1._value if not local_t2p_l282_eccd916f33_1._state else local_t2p_l282_eccd916f33_1.get()
        local_t2p_l283_a60f7df81f_2 = local_t2p_l283_a60f7df81f_2._value if not local_t2p_l283_a60f7df81f_2._state else local_t2p_l283_a60f7df81f_2.get()
        local_t2p_l284_dfa7d30a39_3 = local_t2p_l284_dfa7d30a39_3._value if not local_t2p_l284_dfa7d30a39_3._state else local_t2p_l284_dfa7d30a39_3.get()
        local_t2p_l285_2425caa580_4 = local_t2p_l285_2425caa580_4._value if not local_t2p_l285_2425caa580_4._state else local_t2p_l285_2425caa580_4.get()
        local_t2p_l287_01dde00aec_6 = local_t2p_l287_01dde00aec_6._value if not local_t2p_l287_01dde00aec_6._state else local_t2p_l287_01dde00aec_6.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f, unit_51fda80c043a, unit_ebcdcb486816
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_2 as unit_ebcdcb486816
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f = True
    try:
        value_8 = local_t2p_l281_864fd093f5_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l282_eccd916f33_1
        value_11 = local_t2p_l283_a60f7df81f_2
        value_12 = local_t2p_l287_01dde00aec_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l284_dfa7d30a39_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l285_2425caa580_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l287_01dde00aec_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_fn_4983__b59f043cf2(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b = False
def fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b(state, local_t2p_l424_7b20a309d4_0, local_t2p_l425_ecf64a3b95_1, local_t2p_l426_7af04a8f4d_2, local_t2p_l427_7597dba74e_3, local_t2p_l428_bb839307d8_4, local_t2p_l429_566fb868c4_5, local_t2p_l430_688a88d892_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b"
    if not _by_value:
        local_t2p_l424_7b20a309d4_0 = local_t2p_l424_7b20a309d4_0._value if not local_t2p_l424_7b20a309d4_0._state else local_t2p_l424_7b20a309d4_0.get()
        local_t2p_l425_ecf64a3b95_1 = local_t2p_l425_ecf64a3b95_1._value if not local_t2p_l425_ecf64a3b95_1._state else local_t2p_l425_ecf64a3b95_1.get()
        local_t2p_l426_7af04a8f4d_2 = local_t2p_l426_7af04a8f4d_2._value if not local_t2p_l426_7af04a8f4d_2._state else local_t2p_l426_7af04a8f4d_2.get()
        local_t2p_l427_7597dba74e_3 = local_t2p_l427_7597dba74e_3._value if not local_t2p_l427_7597dba74e_3._state else local_t2p_l427_7597dba74e_3.get()
        local_t2p_l428_bb839307d8_4 = local_t2p_l428_bb839307d8_4._value if not local_t2p_l428_bb839307d8_4._state else local_t2p_l428_bb839307d8_4.get()
        local_t2p_l430_688a88d892_6 = local_t2p_l430_688a88d892_6._value if not local_t2p_l430_688a88d892_6._state else local_t2p_l430_688a88d892_6.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b, unit_218395ffc2aa
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_776_d8cadfe54b = True
    try:
        value_8 = local_t2p_l424_7b20a309d4_0
        value_9 = local_t2p_l425_ecf64a3b95_1
        value_10 = local_t2p_l426_7af04a8f4d_2
        value_11 = local_t2p_l430_688a88d892_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l427_7597dba74e_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l428_bb839307d8_4
        value_16 = _Cell(value_15)
        value_17 = unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_fn_7768__e787b0bf02(state, value_8, value_9, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5(state, local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5"
    if not _by_value:
        local_t2p_l438_aa2616c465_0 = local_t2p_l438_aa2616c465_0._value if not local_t2p_l438_aa2616c465_0._state else local_t2p_l438_aa2616c465_0.get()
        local_t2p_l439_3c123da189_1 = local_t2p_l439_3c123da189_1._value if not local_t2p_l439_3c123da189_1._state else local_t2p_l439_3c123da189_1.get()
        local_t2p_l440_8d797c0d3a_2 = local_t2p_l440_8d797c0d3a_2._value if not local_t2p_l440_8d797c0d3a_2._state else local_t2p_l440_8d797c0d3a_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5, unit_360b8c955253, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5 = True
    try:
        value_4 = local_t2p_l438_aa2616c465_0
        value_5 = local_t2p_l439_3c123da189_1
        value_6 = local_t2p_l440_8d797c0d3a_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_method_7_256ec20b59(state, value_4, value_5, value_7, True)
        return value_8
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
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30 = False
def fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30(state) -> None:
    "Generated function: fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30"
    global _linked_fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30, unit_f5cfba8240aa
    if not _linked_fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_1 as unit_f5cfba8240aa
        _linked_fn_vendor_cordis_src_logger_ts__initializat_fd0527ce30 = True
    try:
        value_1 = unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts__initializat_f75a3155d8(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
