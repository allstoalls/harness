# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_me_b908c1c24c = False
def fn_vendor_loader_src_config_group_ts_t2p_me_b908c1c24c(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_me_b908c1c24c"
    if not _by_value:
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_me_b908c1c24c, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_me_b908c1c24c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_me_b908c1c24c = True
    try:
        value_3 = local_t2p_l22_ac72df1520_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        return value_4
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e = False
def fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
        local_t2p_l41_2e65edf862_1 = local_t2p_l41_2e65edf862_1._value if not local_t2p_l41_2e65edf862_1._state else local_t2p_l41_2e65edf862_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e, unit_259fa5880ff7, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_fa26b3192e = True
    try:
        value_3 = local_t2p_l41_2e65edf862_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "entry_1118", True)
        local_t2p_l42_cf6373f4d7_4 = value_4
        value_6 = "parent"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l43_afdf41e8b9_7 = value_7
        value_9 = local_t2p_l41_2e65edf862_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9, True)
        local_t2p_l44_98e87f3811_10 = value_10
        value_12 = local_t2p_l42_cf6373f4d7_4
        value_13 = local_t2p_l43_afdf41e8b9_7
        value_14 = local_t2p_l44_98e87f3811_10
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_12, value_13, value_14, True, True)
        value_16 = local_t2p_l44_98e87f3811_10
        value_17 = value_16
        value_18 = value_17
        value_19 = local_t2p_l41_2e65edf862_1
        value_20 = local_t2p_l40_8779ef86a9_0
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1):
                return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_8181145357(state, capture0, _Cell(argument1))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _Cell(value_23)
                return value_22(value_24)
            return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_8181145357, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_8181145357), (state, capture0,))
        value_25 = value_22(value_21)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_25, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde(state, local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde"
    if not _by_value:
        local_t2p_l412_d6f2a82f83_0 = local_t2p_l412_d6f2a82f83_0._value if not local_t2p_l412_d6f2a82f83_0._state else local_t2p_l412_d6f2a82f83_0.get()
        local_t2p_l413_db0194291d_1 = local_t2p_l413_db0194291d_1._value if not local_t2p_l413_db0194291d_1._state else local_t2p_l413_db0194291d_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde, unit_22183e80031a, unit_a28d0c353178, unit_de5d9bd8d77f
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source import async_generator_e0f8d319fe as unit_de5d9bd8d77f
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde = True
    try:
        value_3 = local_t2p_l413_db0194291d_1
        value_4 = local_t2p_l413_db0194291d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l412_d6f2a82f83_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_de5d9bd8d77f.fn_t2p_rt_async_generator_ts_jsAsyncGenerat_a234945e5e(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15 = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15(state, local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3, local_t2p_l456_b9221b7e47_4, local_t2p_l457_5c93c63624_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15"
    if not _by_value:
        local_t2p_l452_bb5b1c697e_0 = local_t2p_l452_bb5b1c697e_0._value if not local_t2p_l452_bb5b1c697e_0._state else local_t2p_l452_bb5b1c697e_0.get()
        local_t2p_l453_89415d9cf4_1 = local_t2p_l453_89415d9cf4_1._value if not local_t2p_l453_89415d9cf4_1._state else local_t2p_l453_89415d9cf4_1.get()
        local_t2p_l454_5c168e2a85_2 = local_t2p_l454_5c168e2a85_2._value if not local_t2p_l454_5c168e2a85_2._state else local_t2p_l454_5c168e2a85_2.get()
        local_t2p_l455_0676711305_3 = local_t2p_l455_0676711305_3._value if not local_t2p_l455_0676711305_3._state else local_t2p_l455_0676711305_3.get()
        local_t2p_l457_5c93c63624_5 = local_t2p_l457_5c93c63624_5._value if not local_t2p_l457_5c93c63624_5._state else local_t2p_l457_5c93c63624_5.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15, unit_22183e80031a, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15 = True
    try:
        value_7 = local_t2p_l452_bb5b1c697e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l453_89415d9cf4_1
        value_10 = local_t2p_l457_5c93c63624_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l454_5c168e2a85_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l455_0676711305_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l457_5c93c63624_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_fn_6d488a6eaf(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value
