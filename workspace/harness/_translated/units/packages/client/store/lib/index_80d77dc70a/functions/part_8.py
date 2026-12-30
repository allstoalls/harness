# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_packages_client_store_lib_index_js_t2p_f_4e6b867346(state, local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l267_652bd99482_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_4e6b867346"
    if not _by_value:
        local_t2p_l264_f5e4a8caf5_0 = local_t2p_l264_f5e4a8caf5_0._value if not local_t2p_l264_f5e4a8caf5_0._state else local_t2p_l264_f5e4a8caf5_0.get()
    _leaf_result = None
    value_5 = local_t2p_l264_f5e4a8caf5_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_packages_client_store_lib_index_js_t2p_f_af92778f4d = False
def fn_packages_client_store_lib_index_js_t2p_f_af92778f4d(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, local_t2p_l284_dfa7d30a39_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_af92778f4d"
    if not _by_value:
        local_t2p_l281_864fd093f5_0 = local_t2p_l281_864fd093f5_0._value if not local_t2p_l281_864fd093f5_0._state else local_t2p_l281_864fd093f5_0.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_af92778f4d, unit_51fda80c043a, unit_530bf66cb1b8, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_af92778f4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_af92778f4d = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8, invoke, clone, state._function_code(unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:936", "notifySubscribers", 2.0, "function notifySubscribers(listeners, label, ...args) {\n\tfor (const listener of [...listeners]) try {\n\t\tlistener(...args);\n\t} catch (error) {\n\t\tconsole.error(`${label} subscriber failed:`, error);\n\t}\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l281_864fd093f5_0
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l285_2425caa580_11 = _Cell(value_11)
        value_13 = local_t2p_l285_2425caa580_11
        value_14 = value_13
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_14, True)
        value_16 = _Cell(value_15)
        value_17 = "[client-store]"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_16, value_19], 2)
        local_t2p_l286_8dc26dbca8_20 = _Cell(value_20)
        value_22 = local_t2p_l286_8dc26dbca8_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_23, "notifySubscribers", True, True)
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6 = False
def fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, local_t2p_l305_b60955803d_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6"
    if not _by_value:
        local_t2p_l301_ffbfeb1fe0_0 = local_t2p_l301_ffbfeb1fe0_0._value if not local_t2p_l301_ffbfeb1fe0_0._state else local_t2p_l301_ffbfeb1fe0_0.get()
        local_t2p_l302_10e8864d93_1 = local_t2p_l302_10e8864d93_1._value if not local_t2p_l302_10e8864d93_1._state else local_t2p_l302_10e8864d93_1.get()
        local_t2p_l303_3e82642130_2 = local_t2p_l303_3e82642130_2._value if not local_t2p_l303_3e82642130_2._state else local_t2p_l303_3e82642130_2.get()
        local_t2p_l305_b60955803d_4 = local_t2p_l305_b60955803d_4._value if not local_t2p_l305_b60955803d_4._state else local_t2p_l305_b60955803d_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6, unit_51fda80c043a, unit_530bf66cb1b8
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        _linked_fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6 = True
    try:
        value_6 = local_t2p_l301_ffbfeb1fe0_0
        value_7 = local_t2p_l305_b60955803d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l302_10e8864d93_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l303_3e82642130_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l305_b60955803d_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_f_9acb2a18d0(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_be88e0ca3c = False
def fn_packages_client_store_lib_index_js_t2p_f_be88e0ca3c(state, local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2, local_t2p_l352_a99d0414e6_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_be88e0ca3c"
    if not _by_value:
        local_t2p_l349_5e2d6d5316_0 = local_t2p_l349_5e2d6d5316_0._value if not local_t2p_l349_5e2d6d5316_0._state else local_t2p_l349_5e2d6d5316_0.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_be88e0ca3c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_be88e0ca3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_be88e0ca3c = True
    try:
        value_5 = local_t2p_l349_5e2d6d5316_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        local_t2p_l353_e7ab0aad91_6 = value_6
        value_8 = local_t2p_l353_e7ab0aad91_6
        value_9 = "getState"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l354_3cc7795cc5_11 = value_11
        value_13 = local_t2p_l353_e7ab0aad91_6
        value_14 = local_t2p_l354_3cc7795cc5_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l355_f589554cb5_15 = value_15
        value_17 = local_t2p_l355_f589554cb5_15
        value_18 = local_t2p_l353_e7ab0aad91_6
        value_19 = local_t2p_l354_3cc7795cc5_11
        value_20 = _Vector([], 0)
        local_t2p_l356_bd67c8ae33_20 = _Cell(value_20)
        value_22 = local_t2p_l356_bd67c8ae33_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_9a50e26be6 = False
def fn_packages_client_store_lib_index_js_t2p_f_9a50e26be6(state, local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, local_t2p_l375_d66d67585e_2, local_t2p_l376_fb16f85676_3, local_t2p_l377_3c3776ac74_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_9a50e26be6"
    if not _by_value:
        local_t2p_l373_fd1ef3ff75_0 = local_t2p_l373_fd1ef3ff75_0._value if not local_t2p_l373_fd1ef3ff75_0._state else local_t2p_l373_fd1ef3ff75_0.get()
        local_t2p_l377_3c3776ac74_4 = local_t2p_l377_3c3776ac74_4._value if not local_t2p_l377_3c3776ac74_4._state else local_t2p_l377_3c3776ac74_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_9a50e26be6, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_9a50e26be6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_9a50e26be6 = True
    try:
        value_6 = local_t2p_l373_fd1ef3ff75_0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l377_3c3776ac74_4
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l378_4cbf8bf8ea_10 = _Cell(value_10)
        value_12 = local_t2p_l378_4cbf8bf8ea_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_13, "mutator", True, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_baaa87e6d5 = False
def fn_packages_client_store_lib_index_js_t2p_f_baaa87e6d5(state, local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, local_t2p_l493_fa8f39ed4f_2, local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_baaa87e6d5"
    if not _by_value:
        local_t2p_l491_126243e8fb_0 = local_t2p_l491_126243e8fb_0._value if not local_t2p_l491_126243e8fb_0._state else local_t2p_l491_126243e8fb_0.get()
        local_t2p_l495_67f356c5ec_4 = local_t2p_l495_67f356c5ec_4._value if not local_t2p_l495_67f356c5ec_4._state else local_t2p_l495_67f356c5ec_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_baaa87e6d5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_baaa87e6d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_baaa87e6d5 = True
    try:
        value_6 = local_t2p_l491_126243e8fb_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l496_5b2a6fdfe1_7 = value_7
        value_9 = local_t2p_l496_5b2a6fdfe1_7
        value_10 = "subscribe"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l497_ae6655a79d_12 = value_12
        value_14 = local_t2p_l496_5b2a6fdfe1_7
        value_15 = local_t2p_l497_ae6655a79d_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l498_469f77a78e_16 = value_16
        value_18 = local_t2p_l498_469f77a78e_16
        value_19 = local_t2p_l496_5b2a6fdfe1_7
        value_20 = local_t2p_l497_ae6655a79d_12
        value_21 = local_t2p_l495_67f356c5ec_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l499_e1383f4d52_23 = _Cell(value_23)
        value_25 = local_t2p_l499_e1383f4d52_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_2653cb193e = False
def fn_packages_client_store_lib_index_js_t2p_m_2653cb193e(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_2653cb193e"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_2653cb193e, unit_150b0a3505e0
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_2653cb193e:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        _linked_fn_packages_client_store_lib_index_js_t2p_m_2653cb193e = True
    _leaf_result = None
    value_1 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
