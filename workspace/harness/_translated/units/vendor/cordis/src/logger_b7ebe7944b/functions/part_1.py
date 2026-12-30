# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
        local_t2p_l108_d9cd7b3475_3 = local_t2p_l108_d9cd7b3475_3._value if not local_t2p_l108_d9cd7b3475_3._state else local_t2p_l108_d9cd7b3475_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916, unit_cf188636877f
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916 = True
    try:
        value_5 = local_t2p_l108_d9cd7b3475_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l105_94afa48e74_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l106_ce297db04e_1
        value_10 = _Cell(value_9)
        value_11 = unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_fn_1595__b4779f8d3d(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b = False
def fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
        local_t2p_l160_dba3228c45_1 = local_t2p_l160_dba3228c45_1._value if not local_t2p_l160_dba3228c45_1._state else local_t2p_l160_dba3228c45_1.get()
        local_t2p_l161_56399994a4_2 = local_t2p_l161_56399994a4_2._value if not local_t2p_l161_56399994a4_2._state else local_t2p_l161_56399994a4_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b, unit_360b8c955253, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b = True
    try:
        value_4 = local_t2p_l159_6525af1b89_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l160_dba3228c45_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l161_56399994a4_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l161_56399994a4_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_method_2_07182a9908(state, value_5, value_7, value_9, value_11, True)
        return value_12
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
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_logger_ts_LoggerServic_271afdca43
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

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
    try:
        value_1 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4(state)
            def clone():
                return value_2()
            return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_d_468dfa90e4), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff(state)
            def clone():
                return value_4()
            return _Function(unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff, invoke, clone, state._function_code(unit_ffc8b0d74469.fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440(state)
            def clone():
                return value_8()
            return _Function(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440, invoke, clone, state._function_code(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_module_e_f77a743440), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2(state)
            def clone():
                return value_10()
            return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_module_i_a3b74300c2), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cordis_src_logger_ts_t2p_module_r_93d1a98cae
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cordis/src/logger.ts", True)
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
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
