# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, local_t2p_l1239_e2d518f83b_2, local_t2p_l1240_56958605a0_3, local_t2p_l1241_07ee27cf61_4, local_t2p_l1242_d079ed5c2a_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29"
    if not _by_value:
        local_t2p_l1237_51684aa8a9_0 = local_t2p_l1237_51684aa8a9_0._value if not local_t2p_l1237_51684aa8a9_0._state else local_t2p_l1237_51684aa8a9_0.get()
        local_t2p_l1238_cfe46f1cdd_1 = local_t2p_l1238_cfe46f1cdd_1._value if not local_t2p_l1238_cfe46f1cdd_1._state else local_t2p_l1238_cfe46f1cdd_1.get()
        local_t2p_l1239_e2d518f83b_2 = local_t2p_l1239_e2d518f83b_2._value if not local_t2p_l1239_e2d518f83b_2._state else local_t2p_l1239_e2d518f83b_2.get()
        local_t2p_l1240_56958605a0_3 = local_t2p_l1240_56958605a0_3._value if not local_t2p_l1240_56958605a0_3._state else local_t2p_l1240_56958605a0_3.get()
        local_t2p_l1242_d079ed5c2a_5 = local_t2p_l1242_d079ed5c2a_5._value if not local_t2p_l1242_d079ed5c2a_5._state else local_t2p_l1242_d079ed5c2a_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29, unit_168f5efb5441, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_4 as unit_168f5efb5441
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b5a8d3d29 = True
    try:
        value_7 = local_t2p_l1237_51684aa8a9_0
        value_8 = local_t2p_l1238_cfe46f1cdd_1
        value_9 = local_t2p_l1242_d079ed5c2a_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1239_e2d518f83b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1240_56958605a0_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1242_d079ed5c2a_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_8d95045146(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3(state, local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1, local_t2p_l1298_908198bfe8_2, local_t2p_l1299_edf5fcfe9a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3"
    if not _by_value:
        local_t2p_l1296_9c730cf0af_0 = local_t2p_l1296_9c730cf0af_0._value if not local_t2p_l1296_9c730cf0af_0._state else local_t2p_l1296_9c730cf0af_0.get()
        local_t2p_l1297_92a6578337_1 = local_t2p_l1297_92a6578337_1._value if not local_t2p_l1297_92a6578337_1._state else local_t2p_l1297_92a6578337_1.get()
        local_t2p_l1299_edf5fcfe9a_3 = local_t2p_l1299_edf5fcfe9a_3._value if not local_t2p_l1299_edf5fcfe9a_3._state else local_t2p_l1299_edf5fcfe9a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3, unit_168f5efb5441, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_4 as unit_168f5efb5441
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3 = True
    try:
        value_5 = local_t2p_l1297_92a6578337_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1299_edf5fcfe9a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1296_9c730cf0af_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1299_edf5fcfe9a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
