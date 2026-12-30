# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9 = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_fafb3bcfd9 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945 = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
        local_t2p_l177_6943ff4e80_2 = local_t2p_l177_6943ff4e80_2._value if not local_t2p_l177_6943ff4e80_2._state else local_t2p_l177_6943ff4e80_2.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945, unit_51fda80c043a, unit_d9c6204afeab
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_f as unit_d9c6204afeab
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_b86c818945 = True
    try:
        value_4 = local_t2p_l175_9a4619eb6b_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l176_e12fe5541c_1
        value_7 = local_t2p_l177_6943ff4e80_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_me_f5af08fbae(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105(state, local_t2p_l262_1a84a42345_0, local_t2p_l263_8a9df07565_1, local_t2p_l264_f5e4a8caf5_2, local_t2p_l265_b22032509d_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105"
    if not _by_value:
        local_t2p_l262_1a84a42345_0 = local_t2p_l262_1a84a42345_0._value if not local_t2p_l262_1a84a42345_0._state else local_t2p_l262_1a84a42345_0.get()
        local_t2p_l263_8a9df07565_1 = local_t2p_l263_8a9df07565_1._value if not local_t2p_l263_8a9df07565_1._state else local_t2p_l263_8a9df07565_1.get()
        local_t2p_l264_f5e4a8caf5_2 = local_t2p_l264_f5e4a8caf5_2._value if not local_t2p_l264_f5e4a8caf5_2._state else local_t2p_l264_f5e4a8caf5_2.get()
        local_t2p_l265_b22032509d_3 = local_t2p_l265_b22032509d_3._value if not local_t2p_l265_b22032509d_3._state else local_t2p_l265_b22032509d_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105, unit_3d0c4d3b503e, unit_5f712ce56f7a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_c as unit_5f712ce56f7a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105 = True
    try:
        value_5 = local_t2p_l265_b22032509d_3
        value_6 = local_t2p_l263_8a9df07565_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = local_t2p_l265_b22032509d_3
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "id_3659", True)
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_9, True)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10, True)
        value_12 = local_t2p_l265_b22032509d_3
        value_13 = local_t2p_l262_1a84a42345_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l263_8a9df07565_1
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l264_f5e4a8caf5_2
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _Cell(value_23)
                value_25 = capture2._value if not capture2._state else capture2.get()
                value_26 = _Cell(value_25)
                return value_19(value_22, value_24, value_26)
            return _Function(unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133, invoke, clone, state._function_code(unit_5f712ce56f7a.fn_vendor_loader_src_config_group_ts_t2p_as_5abe425133), (state, capture0, capture1, capture2,))
        value_27 = value_19(value_14, value_16, value_18)
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_27, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6 = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1, local_t2p_l439_3c123da189_2, local_t2p_l440_8d797c0d3a_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6"
    if not _by_value:
        local_t2p_l437_889804e607_0 = local_t2p_l437_889804e607_0._value if not local_t2p_l437_889804e607_0._state else local_t2p_l437_889804e607_0.get()
        local_t2p_l438_aa2616c465_1 = local_t2p_l438_aa2616c465_1._value if not local_t2p_l438_aa2616c465_1._state else local_t2p_l438_aa2616c465_1.get()
        local_t2p_l439_3c123da189_2 = local_t2p_l439_3c123da189_2._value if not local_t2p_l439_3c123da189_2._state else local_t2p_l439_3c123da189_2.get()
        local_t2p_l440_8d797c0d3a_3 = local_t2p_l440_8d797c0d3a_3._value if not local_t2p_l440_8d797c0d3a_3._state else local_t2p_l440_8d797c0d3a_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6, unit_22183e80031a, unit_a28d0c353178, unit_de5d9bd8d77f
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source import async_generator_e0f8d319fe as unit_de5d9bd8d77f
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_eb1f839fa6 = True
    try:
        value_5 = local_t2p_l439_3c123da189_2
        value_6 = local_t2p_l440_8d797c0d3a_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l441_8510a59661_7 = value_7
        value_9 = local_t2p_l438_aa2616c465_1
        value_10 = local_t2p_l441_8510a59661_7
        value_11 = local_t2p_l437_889804e607_0
        value_12 = _Cell(value_11)
        def value_13(capture0):
            def invoke(argument1):
                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03(state, capture0, _Cell(argument1))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                return value_13(value_15)
            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03), (state, capture0,))
        value_16 = value_13(value_12)
        value_17 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_jsAsyncGenerat_836053f58b(state, value_9, value_10, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value
