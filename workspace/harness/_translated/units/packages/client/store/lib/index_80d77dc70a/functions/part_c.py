# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8 = False
def fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1, local_t2p_l279_6d31a1df08_2, local_t2p_l280_ccb2842d97_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8"
    if not _by_value:
        local_t2p_l277_0aa4415d08_0 = local_t2p_l277_0aa4415d08_0._value if not local_t2p_l277_0aa4415d08_0._state else local_t2p_l277_0aa4415d08_0.get()
        local_t2p_l278_ed361bf816_1 = local_t2p_l278_ed361bf816_1._value if not local_t2p_l278_ed361bf816_1._state else local_t2p_l278_ed361bf816_1.get()
        local_t2p_l280_ccb2842d97_3 = local_t2p_l280_ccb2842d97_3._value if not local_t2p_l280_ccb2842d97_3._state else local_t2p_l280_ccb2842d97_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8, unit_36328be6458a, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8 = True
    try:
        value_5 = local_t2p_l278_ed361bf816_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l280_ccb2842d97_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l277_0aa4415d08_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l280_ccb2842d97_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l280_ccb2842d97_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l280_ccb2842d97_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_15, 2.0, True)
        value_17 = unit_36328be6458a.fn_packages_client_store_lib_index_js_notif_6baa841d6d(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_9acb2a18d0 = False
def fn_packages_client_store_lib_index_js_t2p_f_9acb2a18d0(state, local_t2p_l292_88a9b18506_0, local_t2p_l293_f687b2b006_1, local_t2p_l294_45012bf809_2, local_t2p_l295_2000fa4f39_3, local_t2p_l296_e9b6d1fa5b_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_9acb2a18d0"
    if not _by_value:
        local_t2p_l292_88a9b18506_0 = local_t2p_l292_88a9b18506_0._value if not local_t2p_l292_88a9b18506_0._state else local_t2p_l292_88a9b18506_0.get()
        local_t2p_l296_e9b6d1fa5b_4 = local_t2p_l296_e9b6d1fa5b_4._value if not local_t2p_l296_e9b6d1fa5b_4._state else local_t2p_l296_e9b6d1fa5b_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_9acb2a18d0, unit_49228ae20139, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_9acb2a18d0:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_9acb2a18d0 = True
    try:
        value_6 = local_t2p_l292_88a9b18506_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l297_2848b409cc_7 = value_7
        value_9 = local_t2p_l297_2848b409cc_7
        value_10 = "subscribe"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l298_485020c907_12 = value_12
        value_14 = local_t2p_l297_2848b409cc_7
        value_15 = local_t2p_l298_485020c907_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l299_75376850f1_16 = value_16
        value_18 = local_t2p_l299_75376850f1_16
        value_19 = local_t2p_l297_2848b409cc_7
        value_20 = local_t2p_l298_485020c907_12
        value_21 = local_t2p_l296_e9b6d1fa5b_4
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_064b54b899(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                return value_23(value_26)
            return _Function(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_064b54b899, invoke, clone, state._function_code(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_064b54b899), (state, capture0,))
        value_27 = value_23(value_22)
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n\t\tnotifySubscribers([fn], \"[client-store]\");\n\t}", False, True, value_27, True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l300_5837fcac6d_30 = _Cell(value_30)
        value_32 = local_t2p_l300_5837fcac6d_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_33, True)
        value_35 = value_34
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_f79cdbb98a = False
def fn_packages_client_store_lib_index_js_t2p_f_f79cdbb98a(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2, local_t2p_l313_f74b5ddcdd_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_f79cdbb98a"
    if not _by_value:
        local_t2p_l310_3975a271aa_0 = local_t2p_l310_3975a271aa_0._value if not local_t2p_l310_3975a271aa_0._state else local_t2p_l310_3975a271aa_0.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_f79cdbb98a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_f79cdbb98a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_f79cdbb98a = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8, invoke, clone, state._function_code(fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:936", "notifySubscribers", 2.0, "function notifySubscribers(listeners, label, ...args) {\n\tfor (const listener of [...listeners]) try {\n\t\tlistener(...args);\n\t} catch (error) {\n\t\tconsole.error(`${label} subscriber failed:`, error);\n\t}\n}", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l310_3975a271aa_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = "[client-store]"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_11, value_14], 2)
        local_t2p_l314_1c638b37ab_15 = _Cell(value_15)
        value_17 = local_t2p_l314_1c638b37ab_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_18, "notifySubscribers", True, True)
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_ef0d5588e4 = False
def fn_packages_client_store_lib_index_js_t2p_f_ef0d5588e4(state, local_t2p_l407_abe4c55afc_0, local_t2p_l408_0278637f05_1, local_t2p_l409_9f61996219_2, local_t2p_l410_988862de5b_3, local_t2p_l411_d1da75cbbd_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_ef0d5588e4"
    if not _by_value:
        local_t2p_l407_abe4c55afc_0 = local_t2p_l407_abe4c55afc_0._value if not local_t2p_l407_abe4c55afc_0._state else local_t2p_l407_abe4c55afc_0.get()
        local_t2p_l411_d1da75cbbd_4 = local_t2p_l411_d1da75cbbd_4._value if not local_t2p_l411_d1da75cbbd_4._state else local_t2p_l411_d1da75cbbd_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_ef0d5588e4, unit_49228ae20139, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_ef0d5588e4:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_ef0d5588e4 = True
    try:
        value_6 = local_t2p_l407_abe4c55afc_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l412_d6f2a82f83_7 = value_7
        value_9 = local_t2p_l412_d6f2a82f83_7
        value_10 = "setState"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l413_db0194291d_12 = value_12
        value_14 = local_t2p_l412_d6f2a82f83_7
        value_15 = local_t2p_l413_db0194291d_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l414_2e85eb511f_16 = value_16
        value_18 = local_t2p_l414_2e85eb511f_16
        value_19 = local_t2p_l412_d6f2a82f83_7
        value_20 = local_t2p_l413_db0194291d_12
        def value_21():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_643f045e92(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_21()
            return _Function(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_643f045e92, invoke, clone, state._function_code(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_643f045e92), (state, ))
        value_22 = value_21()
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:5505", "devFreeze", 1.0, "function devFreeze(value) {\n\treturn value;\n}", True, True, value_22, True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = local_t2p_l411_d1da75cbbd_4
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l415_301f0c8f2d_27 = _Cell(value_27)
        value_29 = local_t2p_l415_301f0c8f2d_27
        value_30 = value_29
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_30, "devFreeze", True, True)
        value_32 = _Cell(value_31)
        value_33 = True
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_32, value_35], 2)
        local_t2p_l416_80449e707c_36 = _Cell(value_36)
        value_38 = local_t2p_l416_80449e707c_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_39, True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_c9ade17d6d = False
def fn_packages_client_store_lib_index_js_t2p_f_c9ade17d6d(state, local_t2p_l422_e0d8907585_0, local_t2p_l423_fc274b76e1_1, local_t2p_l424_7b20a309d4_2, local_t2p_l425_ecf64a3b95_3, local_t2p_l426_7af04a8f4d_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_c9ade17d6d"
    if not _by_value:
        local_t2p_l422_e0d8907585_0 = local_t2p_l422_e0d8907585_0._value if not local_t2p_l422_e0d8907585_0._state else local_t2p_l422_e0d8907585_0.get()
        local_t2p_l426_7af04a8f4d_4 = local_t2p_l426_7af04a8f4d_4._value if not local_t2p_l426_7af04a8f4d_4._state else local_t2p_l426_7af04a8f4d_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_c9ade17d6d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_c9ade17d6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_c9ade17d6d = True
    try:
        value_6 = None
        try:
            try:
                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "localStorage", True, True)
                local_t2p_l427_7597dba74e_8 = value_8
                value_10 = local_t2p_l427_7597dba74e_8
                value_11 = "setItem"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
                local_t2p_l428_bb839307d8_13 = value_13
                value_15 = local_t2p_l427_7597dba74e_8
                value_16 = local_t2p_l428_bb839307d8_13
                value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
                local_t2p_l429_566fb868c4_17 = value_17
                value_19 = local_t2p_l429_566fb868c4_17
                value_20 = local_t2p_l427_7597dba74e_8
                value_21 = local_t2p_l428_bb839307d8_13
                value_22 = local_t2p_l422_e0d8907585_0
                value_23 = _Cell(value_22)
                def value_24():
                    nonlocal local_t2p_l422_e0d8907585_0, local_t2p_l426_7af04a8f4d_4
                    value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                    local_t2p_l430_688a88d892_25 = value_25
                    value_27 = local_t2p_l430_688a88d892_25
                    value_28 = "stringify"
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                    value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
                    local_t2p_l431_a3c7a6ae7b_30 = value_30
                    value_32 = local_t2p_l430_688a88d892_25
                    value_33 = local_t2p_l431_a3c7a6ae7b_30
                    value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
                    local_t2p_l432_a407c87dff_34 = value_34
                    value_36 = local_t2p_l432_a407c87dff_34
                    value_37 = local_t2p_l430_688a88d892_25
                    value_38 = local_t2p_l431_a3c7a6ae7b_30
                    value_39 = local_t2p_l426_7af04a8f4d_4
                    value_40 = _Cell(value_39)
                    value_41 = _Vector([value_40], 1)
                    local_t2p_l433_9754cc4ce1_41 = _Cell(value_41)
                    value_43 = local_t2p_l433_9754cc4ce1_41
                    value_44 = value_43
                    value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_44, True)
                    value_46 = value_45
                    return value_46
                value_47 = value_24()
                value_48 = _Cell(value_47)
                value_49 = _Vector([value_23, value_48], 2)
                local_t2p_l434_82ee72bd7a_49 = _Cell(value_49)
                value_51 = local_t2p_l434_82ee72bd7a_49
                value_52 = value_51
                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_52, True)
                value_54 = value_53
            except _Thrown as value_7:
                if value_7.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l435_db9aa165d2_54 = _Cell(value_7.value)
                    value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
                    local_t2p_l436_f9299e6a57_56 = value_56
                    value_58 = local_t2p_l436_f9299e6a57_56
                    value_59 = "error"
                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                    value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
                    local_t2p_l437_889804e607_61 = value_61
                    value_63 = local_t2p_l436_f9299e6a57_56
                    value_64 = local_t2p_l437_889804e607_61
                    value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
                    local_t2p_l438_aa2616c465_65 = value_65
                    value_67 = local_t2p_l438_aa2616c465_65
                    value_68 = local_t2p_l436_f9299e6a57_56
                    value_69 = local_t2p_l437_889804e607_61
                    def value_70():
                        nonlocal local_t2p_l422_e0d8907585_0, local_t2p_l426_7af04a8f4d_4
                        value_71 = "snapshot store '"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        value_73 = local_t2p_l422_e0d8907585_0
                        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_73, True)
                        value_75 = "' persistence failed:"
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_74, value_76, True)
                        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_72, value_77, True)
                        value_79 = _Cell(value_78)
                        value_80 = local_t2p_l435_db9aa165d2_54._value if not local_t2p_l435_db9aa165d2_54._state else local_t2p_l435_db9aa165d2_54.get()
                        value_81 = _Cell(value_80)
                        value_82 = _Vector([value_79, value_81], 2)
                        local_t2p_l439_3c123da189_82 = _Cell(value_82)
                        value_84 = local_t2p_l439_3c123da189_82
                        value_85 = value_84
                        return value_85
                    value_86 = value_70()
                    value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_86, True)
                    value_88 = value_87
                else:
                    raise
        except BaseException as value_7:
            value_6 = value_7
        if not isinstance(value_6, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_6):
                    pass
            except BaseException as value_7:
                value_6 = value_7
        if value_6 is not None:
            raise value_6
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_89)
        return None
    except _Return as returned:
        return returned.value
