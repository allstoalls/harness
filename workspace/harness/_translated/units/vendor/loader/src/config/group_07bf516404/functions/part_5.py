# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d9c6204afeab
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_f as unit_d9c6204afeab
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82 = True
    try:
        value_3 = local_t2p_l57_b6d032597d_1
        value_4 = local_t2p_l57_b6d032597d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "tree", True)
        local_t2p_l58_6c79e4146d_6 = value_6
        value_8 = local_t2p_l58_6c79e4146d_6
        value_9 = "ensureId"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l59_1390630493_11 = value_11
        value_13 = local_t2p_l58_6c79e4146d_6
        value_14 = local_t2p_l59_1390630493_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l60_9f8a8b22eb_15 = value_15
        value_17 = local_t2p_l60_9f8a8b22eb_15
        value_18 = local_t2p_l58_6c79e4146d_6
        value_19 = local_t2p_l59_1390630493_11
        value_20 = local_t2p_l57_b6d032597d_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "options_894", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l61_2f58a2b6a6_23 = _Cell(value_23)
        value_25 = local_t2p_l61_2f58a2b6a6_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_28, True)
        value_30 = local_t2p_l57_b6d032597d_1
        value_31 = local_t2p_l56_3eec12e389_0
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1):
                return unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24(state, capture0, _Cell(argument1))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                return value_33(value_35)
            return _Function(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24, invoke, clone, state._function_code(unit_d9c6204afeab.fn_vendor_loader_src_config_group_ts_t2p_as_c915c2cc24), (state, capture0,))
        value_36 = value_33(value_32)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285"
    if not _by_value:
        local_t2p_l63_db453540ac_1 = local_t2p_l63_db453540ac_1._value if not local_t2p_l63_db453540ac_1._state else local_t2p_l63_db453540ac_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285 = True
    try:
        value_3 = local_t2p_l63_db453540ac_1
        value_4 = local_t2p_l63_db453540ac_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e"
    if not _by_value:
        local_t2p_l403_6b35d8057f_1 = local_t2p_l403_6b35d8057f_1._value if not local_t2p_l403_6b35d8057f_1._state else local_t2p_l403_6b35d8057f_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_63d36c5a4e = True
    try:
        value_3 = local_t2p_l403_6b35d8057f_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value
