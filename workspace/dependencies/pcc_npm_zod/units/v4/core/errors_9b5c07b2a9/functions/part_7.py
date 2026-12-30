# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21, unit_05c5b9600a1d, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b761f13e21 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l186_9ff616a9ae_5 = _Cell(value_5)
        value_7 = local_t2p_l186_9ff616a9ae_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115, unit_50c551cad8c1, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_f as unit_50c551cad8c1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bbb010b115 = True
    try:
        def value_1():
            def invoke():
                return unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671(state)
            def clone():
                return value_1()
            return _Function(unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671, invoke, clone, state._function_code(unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "$constructor", "./core.js", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l188_42f5e9db0d_5 = _Cell(value_5)
        value_7 = local_t2p_l188_42f5e9db0d_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_039785893a = False
def fn____npm_cache_packages_e149b34141797f1bdf_039785893a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_039785893a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_039785893a, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_039785893a:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_039785893a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_314f5cf1e9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_314f5cf1e9(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_314f5cf1e9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_314f5cf1e9, unit_92bca863bc9e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_314f5cf1e9:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_1 as unit_92bca863bc9e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_314f5cf1e9 = True
    try:
        value_1 = unit_92bca863bc9e.fn____npm_cache_packages_e149b34141797f1bdf_0b11aa3b13(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
