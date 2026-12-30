# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04 = False
def fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04(state) -> None:
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04, unit_150b0a3505e0, unit_232313f05355, unit_5effed955642, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_e as unit_5effed955642
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04 = True
    try:
        value_1 = state.global_packages_client_store_lib_index_js____ds_7889e99493
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l167_539316a31d_2 = value_2
        value_4 = local_t2p_l167_539316a31d_2
        value_5 = "@deepseek-ai/dsh-client-store"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "id", value_6, True)
        value_8 = local_t2p_l167_539316a31d_2
        def value_9():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_9()
            return _Function(unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8, invoke, clone, state._function_code(unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8), (state, ))
        value_10 = value_9()
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "factory", 1.0, "(require) => {\n\t\treturn Object.defineProperties({}, {\n\t\t\t\"createSnapshotStore\": {\n\t\t\t\tenumerable: true,\n\t\t\t\tget: () => createSnapshotStore\n\t\t\t},\n\t\t\t\"defineStore\": {\n\t\t\t\tenumerable: true,\n\t\t\t\tget: () => defineStore\n\t\t\t},\n\t\t\t\"notifySubscribers\": {\n\t\t\t\tenumerable: true,\n\t\t\t\tget: () => notifySubscribers\n\t\t\t},\n\t\t\t\"shallowEqual\": {\n\t\t\t\tenumerable: true,\n\t\t\t\tget: () => shallowEqual\n\t\t\t}\n\t\t});\n\t}", False, True, value_10, True)
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "factory", value_11, True)
        value_13 = local_t2p_l167_539316a31d_2
        value_14 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_ddd8bf5ae5 = False
def fn_packages_client_store_lib_index_js_t2p_f_ddd8bf5ae5(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_ddd8bf5ae5"
    if not _by_value:
        local_t2p_l230_8e22a7c75d_3 = local_t2p_l230_8e22a7c75d_3._value if not local_t2p_l230_8e22a7c75d_3._state else local_t2p_l230_8e22a7c75d_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_ddd8bf5ae5, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_ddd8bf5ae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_ddd8bf5ae5 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "queueMicrotask", True, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l230_8e22a7c75d_3
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l231_a364d5672e_9 = _Cell(value_9)
        value_11 = local_t2p_l231_a364d5672e_9
        value_12 = value_11
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_12, "queueMicrotask", True, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_1cc0825600 = False
def fn_packages_client_store_lib_index_js_t2p_c_1cc0825600(state, local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l235_26c22d455c_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_1cc0825600"
    if not _by_value:
        local_t2p_l232_30d45adcf1_0 = local_t2p_l232_30d45adcf1_0._value if not local_t2p_l232_30d45adcf1_0._state else local_t2p_l232_30d45adcf1_0.get()
        local_t2p_l233_e0ea624ee3_1 = local_t2p_l233_e0ea624ee3_1._value if not local_t2p_l233_e0ea624ee3_1._state else local_t2p_l233_e0ea624ee3_1.get()
        local_t2p_l235_26c22d455c_3 = local_t2p_l235_26c22d455c_3._value if not local_t2p_l235_26c22d455c_3._state else local_t2p_l235_26c22d455c_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_1cc0825600, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_1cc0825600:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_1cc0825600 = True
    try:
        value_5 = local_t2p_l235_26c22d455c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l232_30d45adcf1_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l233_e0ea624ee3_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l235_26c22d455c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_packages_client_store_lib_index_js_t2p_f_ddd8bf5ae5(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_7b0202841b = False
def fn_packages_client_store_lib_index_js_t2p_f_7b0202841b(state, local_t2p_l236_fe30b3e5b5_0, local_t2p_l237_c486ecb3d7_1, local_t2p_l238_82cc8a8f4f_2, local_t2p_l239_4a1fc9c484_3, local_t2p_l240_b2de68daa3_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_7b0202841b"
    if not _by_value:
        local_t2p_l236_fe30b3e5b5_0 = local_t2p_l236_fe30b3e5b5_0._value if not local_t2p_l236_fe30b3e5b5_0._state else local_t2p_l236_fe30b3e5b5_0.get()
        local_t2p_l237_c486ecb3d7_1 = local_t2p_l237_c486ecb3d7_1._value if not local_t2p_l237_c486ecb3d7_1._state else local_t2p_l237_c486ecb3d7_1.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_7b0202841b, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_7b0202841b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_7b0202841b = True
    try:
        value_6 = False
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
        local_t2p_l241_ea025e53d8_7 = value_7
        value_9 = local_t2p_l237_c486ecb3d7_1
        value_10 = local_t2p_l241_ea025e53d8_7
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_10, True)
        value_12 = local_t2p_l241_ea025e53d8_7
        value_13 = value_12
        value_14 = value_13
        value_15 = local_t2p_l236_fe30b3e5b5_0
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = _Vector([], 0)
        local_t2p_l242_b6edf2537f_17 = _Cell(value_17)
        value_19 = local_t2p_l242_b6edf2537f_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_20, "notify", True, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_0a05ff8ae4 = False
def fn_packages_client_store_lib_index_js_t2p_f_0a05ff8ae4(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_0a05ff8ae4"
    if not _by_value:
        local_t2p_l505_c54c4e8bce_0 = local_t2p_l505_c54c4e8bce_0._value if not local_t2p_l505_c54c4e8bce_0._state else local_t2p_l505_c54c4e8bce_0.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_0a05ff8ae4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_0a05ff8ae4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_0a05ff8ae4 = True
    try:
        value_5 = local_t2p_l505_c54c4e8bce_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        value_7 = 0.0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = value_9
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l509_30ff9f5cf5_13 = value_13
        value_15 = local_t2p_l509_30ff9f5cf5_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l509_30ff9f5cf5_13
            value_17 = value_18
        else:
            value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "localStorage", True, True)
            value_20 = value_19
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = "undefined"
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_23, True)
            value_25 = value_24
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
            value_17 = value_26
        value_27 = value_17
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_29)
        else:
            pass
        value_30 = None
        try:
            try:
                value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "localStorage", True, True)
                local_t2p_l510_f728cb540b_32 = value_32
                value_34 = local_t2p_l510_f728cb540b_32
                value_35 = "removeItem"
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
                local_t2p_l511_fda375da5f_37 = value_37
                value_39 = local_t2p_l510_f728cb540b_32
                value_40 = local_t2p_l511_fda375da5f_37
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
                local_t2p_l512_06d1e42187_41 = value_41
                value_43 = local_t2p_l512_06d1e42187_41
                value_44 = local_t2p_l510_f728cb540b_32
                value_45 = local_t2p_l511_fda375da5f_37
                value_46 = local_t2p_l505_c54c4e8bce_0
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
                value_48 = _Cell(value_47)
                value_49 = _Vector([value_48], 1)
                local_t2p_l513_e75f8ec5d5_49 = _Cell(value_49)
                value_51 = local_t2p_l513_e75f8ec5d5_49
                value_52 = value_51
                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_52, True)
                value_54 = value_53
            except _Thrown as value_31:
                if value_31.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l514_a1b60fd3d9_54 = _Cell(value_31.value)
                else:
                    raise
        except BaseException as value_31:
            value_30 = value_31
        if not isinstance(value_30, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_30):
                    pass
            except BaseException as value_31:
                value_30 = value_31
        if value_30 is not None:
            raise value_30
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_56)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_7633315c7b = False
def fn_packages_client_store_lib_index_js_t2p_c_7633315c7b(state, local_t2p_l588_bc059e6636_0, local_t2p_l589_4a5b73129b_1, local_t2p_l590_c8a82b8591_2, local_t2p_l591_f4ccb114d8_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_7633315c7b"
    if not _by_value:
        local_t2p_l588_bc059e6636_0 = local_t2p_l588_bc059e6636_0._value if not local_t2p_l588_bc059e6636_0._state else local_t2p_l588_bc059e6636_0.get()
        local_t2p_l589_4a5b73129b_1 = local_t2p_l589_4a5b73129b_1._value if not local_t2p_l589_4a5b73129b_1._state else local_t2p_l589_4a5b73129b_1.get()
        local_t2p_l591_f4ccb114d8_3 = local_t2p_l591_f4ccb114d8_3._value if not local_t2p_l591_f4ccb114d8_3._state else local_t2p_l591_f4ccb114d8_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_7633315c7b, unit_5f3e1c5488dd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_7633315c7b:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_a as unit_5f3e1c5488dd
        _linked_fn_packages_client_store_lib_index_js_t2p_c_7633315c7b = True
    try:
        value_5 = local_t2p_l591_f4ccb114d8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l588_bc059e6636_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l589_4a5b73129b_1
        value_10 = _Cell(value_9)
        value_11 = unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value
