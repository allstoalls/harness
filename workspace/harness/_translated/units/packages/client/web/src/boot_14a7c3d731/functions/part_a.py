# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb"
    if not _by_value:
        local_t2p_l88_53a4f681e3_0 = local_t2p_l88_53a4f681e3_0._value if not local_t2p_l88_53a4f681e3_0._state else local_t2p_l88_53a4f681e3_0.get()
        local_t2p_l89_8ab40717a2_1 = local_t2p_l89_8ab40717a2_1._value if not local_t2p_l89_8ab40717a2_1._state else local_t2p_l89_8ab40717a2_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb, unit_a28d0c353178, unit_f1f35b87b8a3
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb = True
    try:
        value_3 = local_t2p_l89_8ab40717a2_1
        value_4 = local_t2p_l89_8ab40717a2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "ctx_3980", value_5, True)
        value_7 = local_t2p_l89_8ab40717a2_1
        value_8 = local_t2p_l88_53a4f681e3_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_39e825005d), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_0 = local_t2p_l133_93c8fd8dd5_0._value if not local_t2p_l133_93c8fd8dd5_0._state else local_t2p_l133_93c8fd8dd5_0.get()
        local_t2p_l134_a802cd0be7_1 = local_t2p_l134_a802cd0be7_1._value if not local_t2p_l134_a802cd0be7_1._state else local_t2p_l134_a802cd0be7_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_cddec741b7ca, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3 = True
    try:
        value_3 = local_t2p_l134_a802cd0be7_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_5 = "web boot: window.__ModuleLoader__ bootstrap facade is missing"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l135_096085a258_8 = _Cell(value_8)
        value_10 = local_t2p_l135_096085a258_8
        value_11 = value_10
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_4, value_11, True)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_12, True)
        value_14 = local_t2p_l134_a802cd0be7_1
        value_15 = local_t2p_l133_93c8fd8dd5_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f(state, local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f"
    if not _by_value:
        local_t2p_l171_a234491217_1 = local_t2p_l171_a234491217_1._value if not local_t2p_l171_a234491217_1._state else local_t2p_l171_a234491217_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_827c21fd0f = True
    try:
        value_3 = local_t2p_l171_a234491217_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e(state, local_t2p_l205_1523613f66_0, local_t2p_l206_5d7f623191_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e"
    if not _by_value:
        local_t2p_l205_1523613f66_0 = local_t2p_l205_1523613f66_0._value if not local_t2p_l205_1523613f66_0._state else local_t2p_l205_1523613f66_0.get()
        local_t2p_l206_5d7f623191_1 = local_t2p_l206_5d7f623191_1._value if not local_t2p_l206_5d7f623191_1._state else local_t2p_l206_5d7f623191_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b90ca878708d, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e = True
    try:
        value_3 = local_t2p_l206_5d7f623191_1
        value_4 = local_t2p_l206_5d7f623191_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "ctx_5261", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "fiber", True)
        local_t2p_l207_f203ca8f52_6 = value_6
        value_8 = local_t2p_l207_f203ca8f52_6
        value_9 = "dispose"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l208_22c452a454_11 = value_11
        value_13 = local_t2p_l207_f203ca8f52_6
        value_14 = local_t2p_l208_22c452a454_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l209_724b6680cc_15 = value_15
        value_17 = local_t2p_l209_724b6680cc_15
        value_18 = local_t2p_l207_f203ca8f52_6
        value_19 = local_t2p_l208_22c452a454_11
        value_20 = _Vector([], 0)
        local_t2p_l210_0f00f135c2_20 = _Cell(value_20)
        value_22 = local_t2p_l210_0f00f135c2_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_25, True)
        value_27 = local_t2p_l206_5d7f623191_1
        value_28 = local_t2p_l205_1523613f66_0
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1):
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f(state, capture0, _Cell(argument1))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_5cd829509f), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_33, True)
        return None
    except _Return as returned:
        return returned.value
