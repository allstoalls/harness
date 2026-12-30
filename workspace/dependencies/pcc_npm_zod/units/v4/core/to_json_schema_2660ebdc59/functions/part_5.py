# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_4ce3bebd88(state, local_t2p_l757_7ae637eae5_0, local_t2p_l758_dbb6fcd482_1, local_t2p_l759_cb36c8a1f3_2, local_t2p_l760_affd952862_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ce3bebd88"
    if not _by_value:
        local_t2p_l760_affd952862_3 = local_t2p_l760_affd952862_3._value if not local_t2p_l760_affd952862_3._state else local_t2p_l760_affd952862_3.get()
    _leaf_result = None
    value_5 = local_t2p_l760_affd952862_3
    _leaf_result = value_5
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5(state, local_t2p_l923_8eaca52f49_0, local_t2p_l924_90476d8159_1, local_t2p_l925_62f5dd8f2e_2, local_t2p_l926_b296909323_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5"
    if not _by_value:
        local_t2p_l923_8eaca52f49_0 = local_t2p_l923_8eaca52f49_0._value if not local_t2p_l923_8eaca52f49_0._state else local_t2p_l923_8eaca52f49_0.get()
        local_t2p_l924_90476d8159_1 = local_t2p_l924_90476d8159_1._value if not local_t2p_l924_90476d8159_1._state else local_t2p_l924_90476d8159_1.get()
        local_t2p_l926_b296909323_3 = local_t2p_l926_b296909323_3._value if not local_t2p_l926_b296909323_3._state else local_t2p_l926_b296909323_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5, unit_3a82fba7b74a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5 = True
    try:
        value_5 = local_t2p_l926_b296909323_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l923_8eaca52f49_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l924_90476d8159_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l926_b296909323_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4(state, local_t2p_l1153_6cd3bb7472_0, local_t2p_l1154_e0e91b4285_1, local_t2p_l1155_4e1c5f6b6a_2, local_t2p_l1156_b2736ff5fa_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4"
    if not _by_value:
        local_t2p_l1153_6cd3bb7472_0 = local_t2p_l1153_6cd3bb7472_0._value if not local_t2p_l1153_6cd3bb7472_0._state else local_t2p_l1153_6cd3bb7472_0.get()
        local_t2p_l1154_e0e91b4285_1 = local_t2p_l1154_e0e91b4285_1._value if not local_t2p_l1154_e0e91b4285_1._state else local_t2p_l1154_e0e91b4285_1.get()
        local_t2p_l1156_b2736ff5fa_3 = local_t2p_l1156_b2736ff5fa_3._value if not local_t2p_l1156_b2736ff5fa_3._state else local_t2p_l1156_b2736ff5fa_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4, unit_51fda80c043a, unit_7a70858af028
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_a as unit_7a70858af028
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1ff46ecb4 = True
    try:
        value_5 = local_t2p_l1154_e0e91b4285_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1156_b2736ff5fa_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1153_6cd3bb7472_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1156_b2736ff5fa_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1156_b2736ff5fa_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1156_b2736ff5fa_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1156_b2736ff5fa_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = local_t2p_l1156_b2736ff5fa_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 4.0, True)
        value_21 = unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_3d51562845(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value
