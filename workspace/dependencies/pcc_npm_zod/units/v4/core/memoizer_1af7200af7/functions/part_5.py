# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0, unit_73e301235121, unit_cad46ea5357d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_d as unit_cad46ea5357d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c, invoke, clone, state._function_code(unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:12241", "memoizer", 0.0, "function memoizer() {\n    return memo;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09, unit_2b68c174cbd6, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:12369", "isBackEdge", 2.0, "function isBackEdge(ctx, value) {\n    const backEdges = ctx[STATE]?.backEdges;\n    return backEdges !== undefined && isRef(value) && backEdges.has(value);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fb36e8edc1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fb36e8edc1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fb36e8edc1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb36e8edc1, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb36e8edc1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb36e8edc1 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCyclicError", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
