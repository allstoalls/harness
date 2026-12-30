# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_f_4fc0faf1ab = False
def fn_packages_client_store_lib_index_js_t2p_f_4fc0faf1ab(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_4fc0faf1ab"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l184_b59a86a168_5 = local_t2p_l184_b59a86a168_5._value if not local_t2p_l184_b59a86a168_5._state else local_t2p_l184_b59a86a168_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_4fc0faf1ab, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_4fc0faf1ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_4fc0faf1ab = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l185_cf50a3ed13_7 = value_7
        value_9 = local_t2p_l185_cf50a3ed13_7
        value_10 = "hasOwn"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l186_9ff616a9ae_12 = value_12
        value_14 = local_t2p_l185_cf50a3ed13_7
        value_15 = local_t2p_l186_9ff616a9ae_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l187_a8ac76b31e_16 = value_16
        value_18 = local_t2p_l187_a8ac76b31e_16
        value_19 = local_t2p_l185_cf50a3ed13_7
        value_20 = local_t2p_l186_9ff616a9ae_12
        value_21 = local_t2p_l180_1b5db7117d_1
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l184_b59a86a168_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l188_42f5e9db0d_25 = _Cell(value_25)
        value_27 = local_t2p_l188_42f5e9db0d_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        local_t2p_l189_8a5c294126_30 = value_30
        value_32 = local_t2p_l189_8a5c294126_30
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l190_f685e4f0ec_35 = value_35
            value_37 = local_t2p_l190_f685e4f0ec_35
            value_38 = "is"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
            local_t2p_l191_cb775d94fb_40 = value_40
            value_42 = local_t2p_l190_f685e4f0ec_35
            value_43 = local_t2p_l191_cb775d94fb_40
            value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
            local_t2p_l192_b4c235048b_44 = value_44
            value_46 = local_t2p_l192_b4c235048b_44
            value_47 = local_t2p_l190_f685e4f0ec_35
            value_48 = local_t2p_l191_cb775d94fb_40
            value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l193_447a231ebb_49 = value_49
            value_51 = local_t2p_l193_447a231ebb_49
            value_52 = "get"
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
            value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
            local_t2p_l194_cfeac37c04_54 = value_54
            value_56 = local_t2p_l193_447a231ebb_49
            value_57 = local_t2p_l194_cfeac37c04_54
            value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
            local_t2p_l195_c327a541d6_58 = value_58
            value_60 = local_t2p_l195_c327a541d6_58
            value_61 = local_t2p_l193_447a231ebb_49
            value_62 = local_t2p_l194_cfeac37c04_54
            value_63 = local_t2p_l179_3f91bb9e57_0
            value_64 = _Cell(value_63)
            value_65 = local_t2p_l184_b59a86a168_5
            value_66 = _Cell(value_65)
            value_67 = _Vector([value_64, value_66], 2)
            local_t2p_l196_c7afb23433_67 = _Cell(value_67)
            value_69 = local_t2p_l196_c7afb23433_67
            value_70 = value_69
            value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_70, True)
            value_72 = value_71
            value_73 = _Cell(value_72)
            value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l197_205f8a75d2_74 = value_74
            value_76 = local_t2p_l197_205f8a75d2_74
            value_77 = "get"
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
            local_t2p_l198_da5bf2b888_79 = value_79
            value_81 = local_t2p_l197_205f8a75d2_74
            value_82 = local_t2p_l198_da5bf2b888_79
            value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
            local_t2p_l199_7c77063e68_83 = value_83
            value_85 = local_t2p_l199_7c77063e68_83
            value_86 = local_t2p_l197_205f8a75d2_74
            value_87 = local_t2p_l198_da5bf2b888_79
            value_88 = local_t2p_l180_1b5db7117d_1
            value_89 = _Cell(value_88)
            value_90 = local_t2p_l184_b59a86a168_5
            value_91 = _Cell(value_90)
            value_92 = _Vector([value_89, value_91], 2)
            local_t2p_l200_41909c15b8_92 = _Cell(value_92)
            value_94 = local_t2p_l200_41909c15b8_92
            value_95 = value_94
            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_95, True)
            value_97 = value_96
            value_98 = _Cell(value_97)
            value_99 = _Vector([value_73, value_98], 2)
            local_t2p_l201_6cec617665_99 = _Cell(value_99)
            value_101 = local_t2p_l201_6cec617665_99
            value_102 = value_101
            value_103 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_102, True)
            value_104 = value_103
            value_34 = value_104
        else:
            value_105 = local_t2p_l189_8a5c294126_30
            value_34 = value_105
        value_106 = value_34
        return value_106
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815 = False
def fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1, local_t2p_l204_5d2babe075_2, local_t2p_l205_1523613f66_3, local_t2p_l206_5d7f623191_4, local_t2p_l207_f203ca8f52_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815"
    if not _by_value:
        local_t2p_l202_29620d5fd4_0 = local_t2p_l202_29620d5fd4_0._value if not local_t2p_l202_29620d5fd4_0._state else local_t2p_l202_29620d5fd4_0.get()
        local_t2p_l203_4e0e49947a_1 = local_t2p_l203_4e0e49947a_1._value if not local_t2p_l203_4e0e49947a_1._state else local_t2p_l203_4e0e49947a_1.get()
        local_t2p_l204_5d2babe075_2 = local_t2p_l204_5d2babe075_2._value if not local_t2p_l204_5d2babe075_2._state else local_t2p_l204_5d2babe075_2.get()
        local_t2p_l205_1523613f66_3 = local_t2p_l205_1523613f66_3._value if not local_t2p_l205_1523613f66_3._state else local_t2p_l205_1523613f66_3.get()
        local_t2p_l207_f203ca8f52_5 = local_t2p_l207_f203ca8f52_5._value if not local_t2p_l207_f203ca8f52_5._state else local_t2p_l207_f203ca8f52_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815 = True
    try:
        value_7 = local_t2p_l202_29620d5fd4_0
        value_8 = local_t2p_l203_4e0e49947a_1
        value_9 = local_t2p_l207_f203ca8f52_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l204_5d2babe075_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l205_1523613f66_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l207_f203ca8f52_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_packages_client_store_lib_index_js_t2p_f_4fc0faf1ab(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_458a904c06 = False
def fn_packages_client_store_lib_index_js_t2p_c_458a904c06(state, local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_458a904c06"
    if not _by_value:
        local_t2p_l445_8af2c7bced_0 = local_t2p_l445_8af2c7bced_0._value if not local_t2p_l445_8af2c7bced_0._state else local_t2p_l445_8af2c7bced_0.get()
        local_t2p_l446_a340583acc_1 = local_t2p_l446_a340583acc_1._value if not local_t2p_l446_a340583acc_1._state else local_t2p_l446_a340583acc_1.get()
        local_t2p_l448_5962b1b3fa_3 = local_t2p_l448_5962b1b3fa_3._value if not local_t2p_l448_5962b1b3fa_3._state else local_t2p_l448_5962b1b3fa_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_458a904c06, unit_51fda80c043a, unit_5effed955642
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_458a904c06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_e as unit_5effed955642
        _linked_fn_packages_client_store_lib_index_js_t2p_c_458a904c06 = True
    try:
        value_5 = local_t2p_l446_a340583acc_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l448_5962b1b3fa_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l445_8af2c7bced_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l448_5962b1b3fa_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l448_5962b1b3fa_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_5effed955642.fn_packages_client_store_lib_index_js_creat_38af82cd9d(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_c5bdd44344 = False
def fn_packages_client_store_lib_index_js_t2p_f_c5bdd44344(state, local_t2p_l556_15b400df29_0, local_t2p_l557_e2803761bd_1, local_t2p_l558_a50ee4c0e6_2):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_c5bdd44344"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_c5bdd44344, unit_73e301235121
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_c5bdd44344:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_store_lib_index_js_t2p_f_c5bdd44344 = True
    try:
        def value_4():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_store_lib_index_js_t2p_c_458a904c06(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_4()
            return _Function(fn_packages_client_store_lib_index_js_t2p_c_458a904c06, invoke, clone, state._function_code(fn_packages_client_store_lib_index_js_t2p_c_458a904c06), (state, ))
        value_5 = value_4()
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:3584", "createSnapshotStore", 2.0, "function createSnapshotStore(init, opts) {\n\tconst withSelector = subscribeWithSelector(() => init);\n\tconst api = createStore()(withSelector);\n\tif (opts?.persist) attachPersistence(api, opts.persist.name);\n\tlet subscribe = (fn) => api.subscribe(() => {\n\t\tnotifySubscribers([fn], \"[client-store]\");\n\t});\n\tif (opts?.flush === \"raf\") {\n\t\tconst listeners = /* @__PURE__ */ new Set();\n\t\tconst flush = rafBatch(() => {\n\t\t\tnotifySubscribers(listeners, \"[client-store]\");\n\t\t});\n\t\tapi.subscribe(flush);\n\t\tsubscribe = (fn) => {\n\t\t\tlisteners.add(fn);\n\t\t\treturn () => {\n\t\t\t\tlisteners.delete(fn);\n\t\t\t};\n\t\t};\n\t}\n\treturn {\n\t\tgetSnapshot: () => api.getState(),\n\t\tsubscribe: (fn) => subscribe(fn),\n\t\tupdate: (mutator) => {\n\t\t\tapi.setState(produce(api.getState(), (draft) => {\n\t\t\t\tmutator(draft);\n\t\t\t}), true);\n\t\t},\n\t\tset: (next) => {\n\t\t\tapi.setState(devFreeze(next), true);\n\t\t}\n\t};\n}", True, True, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062 = False
def fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062(state, local_t2p_l577_ad277bd12b_0, local_t2p_l578_3cf192e1e4_1, local_t2p_l579_5663c96628_2, local_t2p_l580_2e3b90f1e5_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062"
    if not _by_value:
        local_t2p_l577_ad277bd12b_0 = local_t2p_l577_ad277bd12b_0._value if not local_t2p_l577_ad277bd12b_0._state else local_t2p_l577_ad277bd12b_0.get()
        local_t2p_l578_3cf192e1e4_1 = local_t2p_l578_3cf192e1e4_1._value if not local_t2p_l578_3cf192e1e4_1._state else local_t2p_l578_3cf192e1e4_1.get()
        local_t2p_l580_2e3b90f1e5_3 = local_t2p_l580_2e3b90f1e5_3._value if not local_t2p_l580_2e3b90f1e5_3._state else local_t2p_l580_2e3b90f1e5_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062, unit_a2b21822952d
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_4 as unit_a2b21822952d
        _linked_fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062 = True
    try:
        value_5 = local_t2p_l580_2e3b90f1e5_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l577_ad277bd12b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l578_3cf192e1e4_1
        value_10 = _Cell(value_9)
        value_11 = unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_f_4715d82bf7(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c = False
def fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c"
    global _linked_fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c, unit_73e301235121
    if not _linked_fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_store_lib_index_js_t2p_c_458a904c06(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_packages_client_store_lib_index_js_t2p_c_458a904c06, invoke, clone, state._function_code(fn_packages_client_store_lib_index_js_t2p_c_458a904c06), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:3584", "createSnapshotStore", 2.0, "function createSnapshotStore(init, opts) {\n\tconst withSelector = subscribeWithSelector(() => init);\n\tconst api = createStore()(withSelector);\n\tif (opts?.persist) attachPersistence(api, opts.persist.name);\n\tlet subscribe = (fn) => api.subscribe(() => {\n\t\tnotifySubscribers([fn], \"[client-store]\");\n\t});\n\tif (opts?.flush === \"raf\") {\n\t\tconst listeners = /* @__PURE__ */ new Set();\n\t\tconst flush = rafBatch(() => {\n\t\t\tnotifySubscribers(listeners, \"[client-store]\");\n\t\t});\n\t\tapi.subscribe(flush);\n\t\tsubscribe = (fn) => {\n\t\t\tlisteners.add(fn);\n\t\t\treturn () => {\n\t\t\t\tlisteners.delete(fn);\n\t\t\t};\n\t\t};\n\t}\n\treturn {\n\t\tgetSnapshot: () => api.getState(),\n\t\tsubscribe: (fn) => subscribe(fn),\n\t\tupdate: (mutator) => {\n\t\t\tapi.setState(produce(api.getState(), (draft) => {\n\t\t\t\tmutator(draft);\n\t\t\t}), true);\n\t\t},\n\t\tset: (next) => {\n\t\t\tapi.setState(devFreeze(next), true);\n\t\t}\n\t};\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
