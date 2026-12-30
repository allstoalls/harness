# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef07fe3fd5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef07fe3fd5(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef07fe3fd5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef07fe3fd5, unit_5f1acd6a945c, unit_cf0af30de88f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef07fe3fd5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef07fe3fd5 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_897962da4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_897962da4c(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2, local_t2p_l453_89415d9cf4_3, local_t2p_l454_5c168e2a85_4, local_t2p_l455_0676711305_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_897962da4c"
    if not _by_value:
        local_t2p_l450_ac16e4845a_0 = local_t2p_l450_ac16e4845a_0._value if not local_t2p_l450_ac16e4845a_0._state else local_t2p_l450_ac16e4845a_0.get()
        local_t2p_l451_be64301109_1 = local_t2p_l451_be64301109_1._value if not local_t2p_l451_be64301109_1._state else local_t2p_l451_be64301109_1.get()
        local_t2p_l452_bb5b1c697e_2 = local_t2p_l452_bb5b1c697e_2._value if not local_t2p_l452_bb5b1c697e_2._state else local_t2p_l452_bb5b1c697e_2.get()
        local_t2p_l453_89415d9cf4_3 = local_t2p_l453_89415d9cf4_3._value if not local_t2p_l453_89415d9cf4_3._state else local_t2p_l453_89415d9cf4_3.get()
        local_t2p_l455_0676711305_5 = local_t2p_l455_0676711305_5._value if not local_t2p_l455_0676711305_5._state else local_t2p_l455_0676711305_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_897962da4c, unit_3b63b15b2615, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_897962da4c:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_897962da4c = True
    try:
        value_7 = local_t2p_l450_ac16e4845a_0
        value_8 = local_t2p_l451_be64301109_1
        value_9 = local_t2p_l455_0676711305_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l452_bb5b1c697e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l453_89415d9cf4_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l455_0676711305_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_331c5c3acf(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889(state, local_t2p_l1201_bfcf2f5176_0, local_t2p_l1202_1dbed34ea7_1, local_t2p_l1203_39f90e2dc3_2, local_t2p_l1204_5d71d4aaad_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889"
    if not _by_value:
        local_t2p_l1201_bfcf2f5176_0 = local_t2p_l1201_bfcf2f5176_0._value if not local_t2p_l1201_bfcf2f5176_0._state else local_t2p_l1201_bfcf2f5176_0.get()
        local_t2p_l1202_1dbed34ea7_1 = local_t2p_l1202_1dbed34ea7_1._value if not local_t2p_l1202_1dbed34ea7_1._state else local_t2p_l1202_1dbed34ea7_1.get()
        local_t2p_l1204_5d71d4aaad_3 = local_t2p_l1204_5d71d4aaad_3._value if not local_t2p_l1204_5d71d4aaad_3._state else local_t2p_l1204_5d71d4aaad_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889, unit_19a025ef17d0, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_d as unit_19a025ef17d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889 = True
    try:
        value_5 = local_t2p_l1204_5d71d4aaad_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1201_bfcf2f5176_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1202_1dbed34ea7_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1204_5d71d4aaad_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1204_5d71d4aaad_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_e6d78c40e4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e8bd056f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e8bd056f7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e8bd056f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e8bd056f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e8bd056f7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e8bd056f7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckLessThan", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d53bf8bb6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_d53bf8bb6f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d53bf8bb6f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d53bf8bb6f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d53bf8bb6f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d53bf8bb6f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckEndsWith", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
