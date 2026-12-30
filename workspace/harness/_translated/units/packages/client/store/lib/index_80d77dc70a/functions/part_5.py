# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_c_7a316178f4 = False
def fn_packages_client_store_lib_index_js_t2p_c_7a316178f4(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2, local_t2p_l309_1a90556cb8_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_7a316178f4"
    if not _by_value:
        local_t2p_l306_e215249c92_0 = local_t2p_l306_e215249c92_0._value if not local_t2p_l306_e215249c92_0._state else local_t2p_l306_e215249c92_0.get()
        local_t2p_l307_165bfd6498_1 = local_t2p_l307_165bfd6498_1._value if not local_t2p_l307_165bfd6498_1._state else local_t2p_l307_165bfd6498_1.get()
        local_t2p_l309_1a90556cb8_3 = local_t2p_l309_1a90556cb8_3._value if not local_t2p_l309_1a90556cb8_3._state else local_t2p_l309_1a90556cb8_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_7a316178f4, unit_36328be6458a, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_7a316178f4:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_7a316178f4 = True
    try:
        value_5 = local_t2p_l307_165bfd6498_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l309_1a90556cb8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l306_e215249c92_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l309_1a90556cb8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_36328be6458a.fn_packages_client_store_lib_index_js_rafBa_f994ec54b8(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_f5b48618de = False
def fn_packages_client_store_lib_index_js_t2p_f_f5b48618de(state, local_t2p_l449_a4336b834a_0, local_t2p_l450_ac16e4845a_1, local_t2p_l451_be64301109_2, local_t2p_l452_bb5b1c697e_3, local_t2p_l453_89415d9cf4_4, local_t2p_l454_5c168e2a85_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_f5b48618de"
    if not _by_value:
        local_t2p_l449_a4336b834a_0 = local_t2p_l449_a4336b834a_0._value if not local_t2p_l449_a4336b834a_0._state else local_t2p_l449_a4336b834a_0.get()
        local_t2p_l450_ac16e4845a_1 = local_t2p_l450_ac16e4845a_1._value if not local_t2p_l450_ac16e4845a_1._state else local_t2p_l450_ac16e4845a_1.get()
        local_t2p_l454_5c168e2a85_5 = local_t2p_l454_5c168e2a85_5._value if not local_t2p_l454_5c168e2a85_5._state else local_t2p_l454_5c168e2a85_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_f5b48618de, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_f5b48618de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_packages_client_store_lib_index_js_t2p_f_f5b48618de = True
    try:
        value_7 = local_t2p_l449_a4336b834a_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _Vector([], 0)
        local_t2p_l455_0676711305_10 = _Cell(value_10)
        value_12 = local_t2p_l455_0676711305_10._value if not local_t2p_l455_0676711305_10._state else local_t2p_l455_0676711305_10.get()
        value_13 = local_t2p_l454_5c168e2a85_5
        value_14 = value_12.capacity
        try:
            value_12.cells.append(_Cell(value_13))
            value_15 = len(value_12.cells)
            value_12.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
            if value_12.capacity != value_14:
                value_12.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_16 = local_t2p_l455_0676711305_10
        value_17 = local_t2p_l450_ac16e4845a_1
        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_16, value_17, True)
        value_19 = local_t2p_l455_0676711305_10
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_20, "mutate", True, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_d76b06a573 = False
def fn_packages_client_store_lib_index_js_t2p_f_d76b06a573(state, local_t2p_l478_ae37251f97_0, local_t2p_l479_05409d6a8c_1, local_t2p_l480_3616a0eccc_2, local_t2p_l481_b96326ab50_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_d76b06a573"
    if not _by_value:
        local_t2p_l478_ae37251f97_0 = local_t2p_l478_ae37251f97_0._value if not local_t2p_l478_ae37251f97_0._state else local_t2p_l478_ae37251f97_0.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_d76b06a573, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_d76b06a573:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_d76b06a573 = True
    try:
        value_5 = local_t2p_l478_ae37251f97_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        local_t2p_l482_951451dd01_6 = value_6
        value_8 = local_t2p_l482_951451dd01_6
        value_9 = "getSnapshot"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l483_22f2ebc3d5_11 = value_11
        value_13 = local_t2p_l482_951451dd01_6
        value_14 = local_t2p_l483_22f2ebc3d5_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l484_6f79ce13b2_15 = value_15
        value_17 = local_t2p_l484_6f79ce13b2_15
        value_18 = local_t2p_l482_951451dd01_6
        value_19 = local_t2p_l483_22f2ebc3d5_11
        value_20 = _Vector([], 0)
        local_t2p_l485_5c45851d91_20 = _Cell(value_20)
        value_22 = local_t2p_l485_5c45851d91_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa = False
def fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa(state, local_t2p_l563_4270d02cdb_0, local_t2p_l564_efa1141083_1, local_t2p_l565_579a05e406_2, local_t2p_l566_9f1d9cc683_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa"
    if not _by_value:
        local_t2p_l563_4270d02cdb_0 = local_t2p_l563_4270d02cdb_0._value if not local_t2p_l563_4270d02cdb_0._state else local_t2p_l563_4270d02cdb_0.get()
        local_t2p_l564_efa1141083_1 = local_t2p_l564_efa1141083_1._value if not local_t2p_l564_efa1141083_1._state else local_t2p_l564_efa1141083_1.get()
        local_t2p_l566_9f1d9cc683_3 = local_t2p_l566_9f1d9cc683_3._value if not local_t2p_l566_9f1d9cc683_3._state else local_t2p_l566_9f1d9cc683_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa, unit_51fda80c043a, unit_dd5ac2d3ca7d
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_3 as unit_dd5ac2d3ca7d
        _linked_fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa = True
    try:
        value_5 = local_t2p_l564_efa1141083_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l566_9f1d9cc683_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l563_4270d02cdb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l566_9f1d9cc683_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_defin_63ee73baa2(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
