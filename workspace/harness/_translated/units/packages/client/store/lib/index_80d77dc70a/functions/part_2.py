# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b = False
def fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b, unit_cd8f1bf3f4c0
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b:
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc = False
def fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2, local_t2p_l338_73e917c1d2_3, local_t2p_l339_697156627f_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc"
    if not _by_value:
        local_t2p_l335_a902c26e78_0 = local_t2p_l335_a902c26e78_0._value if not local_t2p_l335_a902c26e78_0._state else local_t2p_l335_a902c26e78_0.get()
        local_t2p_l339_697156627f_4 = local_t2p_l339_697156627f_4._value if not local_t2p_l339_697156627f_4._state else local_t2p_l339_697156627f_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc, unit_51fda80c043a, unit_7b3fe7ddb961, unit_870c0fcb16d1, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_b as unit_870c0fcb16d1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc = True
    try:
        value_6 = local_t2p_l335_a902c26e78_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        local_t2p_l340_8671252379_7 = value_7
        value_9 = local_t2p_l340_8671252379_7
        value_10 = "add"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l341_e05c5baa67_12 = value_12
        value_14 = local_t2p_l340_8671252379_7
        value_15 = local_t2p_l341_e05c5baa67_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l342_b343c6b969_16 = value_16
        value_18 = local_t2p_l342_b343c6b969_16
        value_19 = local_t2p_l340_8671252379_7
        value_20 = local_t2p_l341_e05c5baa67_12
        value_21 = local_t2p_l339_697156627f_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l343_a5205c3b57_23 = _Cell(value_23)
        value_25 = local_t2p_l343_a5205c3b57_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l335_a902c26e78_0
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l339_697156627f_4
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                return value_33(value_35, value_38)
            return _Function(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7, invoke, clone, state._function_code(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7), (state, capture0, capture1,))
        value_39 = value_33(value_30, value_32)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n\t\t\t\tlisteners.delete(fn);\n\t\t\t}", False, True, value_39, True)
        return value_40
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_92fcba791f = False
def fn_packages_client_store_lib_index_js_t2p_f_92fcba791f(state, local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1, local_t2p_l522_60f1e343f3_2, local_t2p_l523_dc52ff6926_3, local_t2p_l524_fe15ee999e_4, local_t2p_l525_a3d70e171d_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_92fcba791f"
    if not _by_value:
        local_t2p_l520_24a0ed1c81_0 = local_t2p_l520_24a0ed1c81_0._value if not local_t2p_l520_24a0ed1c81_0._state else local_t2p_l520_24a0ed1c81_0.get()
        local_t2p_l525_a3d70e171d_5 = local_t2p_l525_a3d70e171d_5._value if not local_t2p_l525_a3d70e171d_5._state else local_t2p_l525_a3d70e171d_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_92fcba791f, unit_0512a5b21d7f, unit_232313f05355, unit_3d0c4d3b503e, unit_49228ae20139, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8503b917afb1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a2b21822952d, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_dd5ac2d3ca7d, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_92fcba791f:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_4 as unit_a2b21822952d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_3 as unit_dd5ac2d3ca7d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_t2p_f_92fcba791f = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "persistKey", False, True)
        local_t2p_l526_573d1a5220_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "store", False, True)
        local_t2p_l527_e0c5459c24_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "actions", False, True)
        local_t2p_l528_c499f3437c_11 = value_11
        value_13 = local_t2p_l526_573d1a5220_7
        value_14 = local_t2p_l520_24a0ed1c81_0
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "persist", True)
        value_16 = 0.0
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = value_18
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_15, value_19, True)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_25 = 0.0
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_28 = value_27
            value_24 = value_28
        else:
            value_29 = local_t2p_l525_a3d70e171d_5
            value_30 = 0.0
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_33 = value_32
            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_29, value_33, True)
            value_35 = value_34
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
            if value_37:
                value_39 = local_t2p_l520_24a0ed1c81_0
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "persist", True)
                value_38 = value_40
            else:
                value_41 = ""
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                value_43 = local_t2p_l520_24a0ed1c81_0
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "persist", True)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_44, True)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_42, value_45, True)
                value_47 = "."
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                value_49 = local_t2p_l525_a3d70e171d_5
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_49, True)
                value_51 = ""
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_52, True)
                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_48, value_53, True)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_46, value_54, True)
                value_38 = value_55
            value_24 = value_38
        value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_24, True)
        value_57 = local_t2p_l527_e0c5459c24_9
        def value_58():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_458a904c06(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_58()
            return _Function(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_458a904c06, invoke, clone, state._function_code(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_458a904c06), (state, ))
        value_59 = value_58()
        value_60 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:3584", "createSnapshotStore", 2.0, "function createSnapshotStore(init, opts) {\n\tconst withSelector = subscribeWithSelector(() => init);\n\tconst api = createStore()(withSelector);\n\tif (opts?.persist) attachPersistence(api, opts.persist.name);\n\tlet subscribe = (fn) => api.subscribe(() => {\n\t\tnotifySubscribers([fn], \"[client-store]\");\n\t});\n\tif (opts?.flush === \"raf\") {\n\t\tconst listeners = /* @__PURE__ */ new Set();\n\t\tconst flush = rafBatch(() => {\n\t\t\tnotifySubscribers(listeners, \"[client-store]\");\n\t\t});\n\t\tapi.subscribe(flush);\n\t\tsubscribe = (fn) => {\n\t\t\tlisteners.add(fn);\n\t\t\treturn () => {\n\t\t\t\tlisteners.delete(fn);\n\t\t\t};\n\t\t};\n\t}\n\treturn {\n\t\tgetSnapshot: () => api.getState(),\n\t\tsubscribe: (fn) => subscribe(fn),\n\t\tupdate: (mutator) => {\n\t\t\tapi.setState(produce(api.getState(), (draft) => {\n\t\t\t\tmutator(draft);\n\t\t\t}), true);\n\t\t},\n\t\tset: (next) => {\n\t\t\tapi.setState(devFreeze(next), true);\n\t\t}\n\t};\n}", True, True, value_59, True)
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_62 = local_t2p_l520_24a0ed1c81_0
        local_t2p_l529_e1ecbfe862_62 = value_62
        value_64 = local_t2p_l529_e1ecbfe862_62
        value_65 = "init"
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
        local_t2p_l530_ba9203539e_67 = value_67
        value_69 = local_t2p_l529_e1ecbfe862_62
        value_70 = local_t2p_l530_ba9203539e_67
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
        local_t2p_l531_fc838e851f_71 = value_71
        value_73 = local_t2p_l531_fc838e851f_71
        value_74 = local_t2p_l529_e1ecbfe862_62
        value_75 = local_t2p_l530_ba9203539e_67
        value_76 = _Vector([], 0)
        local_t2p_l532_691e756ac2_76 = _Cell(value_76)
        value_78 = local_t2p_l532_691e756ac2_76
        value_79 = value_78
        value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_79, True)
        value_81 = value_80
        value_82 = _Cell(value_81)
        value_83 = local_t2p_l526_573d1a5220_7
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
        value_85 = 0.0
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_88 = value_87
        value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_84, value_88, True)
        value_90 = not (value_89)
        value_91 = value_90
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_92, True)
        if value_93:
            value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l533_ecda6dd5e5_95 = value_95
            value_97 = local_t2p_l533_ecda6dd5e5_95
            value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l534_4bfc2a95c8_98 = value_98
            value_100 = local_t2p_l534_4bfc2a95c8_98
            value_101 = local_t2p_l526_573d1a5220_7
            value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101, True)
            value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_100, "name", value_102, True)
            value_104 = local_t2p_l534_4bfc2a95c8_98
            value_105 = value_104
            value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_97, "persist", value_105, True)
            value_107 = local_t2p_l533_ecda6dd5e5_95
            value_108 = value_107
            value_94 = value_108
        else:
            value_109 = 0.0
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_109,))
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_112 = value_111
            value_94 = value_112
        value_113 = _Cell(value_94)
        value_114 = _Vector([value_82, value_113], 2)
        local_t2p_l535_ce7ac7303c_114 = _Cell(value_114)
        value_116 = local_t2p_l535_ce7ac7303c_114
        value_117 = value_116
        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_60, value_61, value_117, "createSnapshotStore", True, True)
        value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_118, True)
        value_120 = local_t2p_l528_c499f3437c_11
        value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l536_9efe786c56_121 = value_121
        value_123 = local_t2p_l536_9efe786c56_121
        value_124 = value_123
        value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_124, True)
        value_126 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l537_b6bbef3564_126 = value_126
        value_128 = local_t2p_l537_b6bbef3564_126
        value_129 = "keys"
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_128, value_130, True)
        local_t2p_l538_5b7157ca52_131 = value_131
        value_133 = local_t2p_l537_b6bbef3564_126
        value_134 = local_t2p_l538_5b7157ca52_131
        value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_133, value_134, True)
        local_t2p_l539_8d81df9e6d_135 = value_135
        value_137 = local_t2p_l539_8d81df9e6d_135
        value_138 = local_t2p_l537_b6bbef3564_126
        value_139 = local_t2p_l538_5b7157ca52_131
        value_140 = local_t2p_l520_24a0ed1c81_0
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, "actions", True)
        value_142 = _Cell(value_141)
        value_143 = _Vector([value_142], 1)
        local_t2p_l540_bee0969299_143 = _Cell(value_143)
        value_145 = local_t2p_l540_bee0969299_143
        value_146 = value_145
        value_147 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_137, value_138, value_139, value_146, True)
        value_148 = value_147
        value_149 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_148, True)
        local_t2p_l541_21c83f85b0_149 = value_149
        value_151 = local_t2p_l541_21c83f85b0_149
        value_152 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_151, 0.0, True)
        local_t2p_l542_38d677de85_152 = value_152
        value_154 = None
        try:
            try:
                while True:
                    value_156 = local_t2p_l542_38d677de85_152
                    value_157 = value_156 >= 0.0
                    value_158 = value_157
                    if not value_158:
                        break
                    try:
                        def value_159():
                            nonlocal local_t2p_l520_24a0ed1c81_0, local_t2p_l525_a3d70e171d_5, local_t2p_l542_38d677de85_152
                            value_160 = local_t2p_l541_21c83f85b0_149
                            value_161 = local_t2p_l542_38d677de85_152
                            value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_160, value_161, True)
                            value_163 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_162, True)
                            local_t2p_l543_2f6cc98940_163 = value_163
                            value_165 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mutate", False, True)
                            local_t2p_l544_4bfd037262_165 = value_165
                            value_167 = local_t2p_l544_4bfd037262_165
                            value_168 = local_t2p_l520_24a0ed1c81_0
                            value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, "actions", True)
                            value_170 = local_t2p_l543_2f6cc98940_163
                            value_171 = value_170
                            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                            value_173 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_169, value_172, True)
                            value_174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_173, True)
                            value_175 = local_t2p_l528_c499f3437c_11
                            value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175, True)
                            local_t2p_l545_923cc8f8e1_176 = value_176
                            value_178 = local_t2p_l543_2f6cc98940_163
                            value_179 = value_178
                            value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                            local_t2p_l546_a6850d7b55_180 = value_180
                            value_182 = local_t2p_l527_e0c5459c24_9
                            value_183 = _Cell(value_182)
                            value_184 = local_t2p_l544_4bfd037262_165
                            value_185 = _Cell(value_184)
                            def value_186(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_187 = capture0._value if not capture0._state else capture0.get()
                                    value_188 = _Cell(value_187)
                                    value_189 = capture1._value if not capture1._state else capture1.get()
                                    value_190 = _Cell(value_189)
                                    return value_186(value_188, value_190)
                                return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b), (state, capture0, capture1,))
                            value_191 = value_186(value_183, value_185)
                            value_192 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "(...params) => {\n\t\t\t\t\tstore.update((draft) => {\n\t\t\t\t\t\tmutate(draft, ...params);\n\t\t\t\t\t});\n\t\t\t\t}", False, True, value_191, True)
                            local_t2p_l547_9596fa1b52_192 = value_192
                            value_194 = local_t2p_l545_923cc8f8e1_176
                            value_195 = local_t2p_l546_a6850d7b55_180
                            value_196 = local_t2p_l547_9596fa1b52_192
                            value_197 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_194, value_195, value_196, True, True)
                            value_198 = local_t2p_l547_9596fa1b52_192
                            value_199 = value_198
                            value_200 = value_199
                        value_159()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_201():
                            nonlocal local_t2p_l520_24a0ed1c81_0, local_t2p_l525_a3d70e171d_5, local_t2p_l542_38d677de85_152
                            value_202 = local_t2p_l541_21c83f85b0_149
                            value_203 = local_t2p_l542_38d677de85_152
                            value_204 = value_203 + 1.0
                            value_205 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_202, value_204, True)
                            local_t2p_l542_38d677de85_152 = value_205
                        value_201()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_155:
                if value_155.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l548_ea772ff224_205 = _Cell(value_155.value)
                    value_207 = None
                    try:
                        try:
                            def value_209():
                                nonlocal local_t2p_l520_24a0ed1c81_0, local_t2p_l525_a3d70e171d_5, local_t2p_l542_38d677de85_152
                                value_210 = local_t2p_l541_21c83f85b0_149
                                value_211 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_210, True)
                            value_209()
                        except _Thrown as value_208:
                            if value_208.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l549_ee579b0f4e_211 = _Cell(value_208.value)
                            else:
                                raise
                    except BaseException as value_208:
                        value_207 = value_208
                    if not isinstance(value_207, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_207):
                                pass
                        except BaseException as value_208:
                            value_207 = value_208
                    if value_207 is not None:
                        raise value_207
                    value_213 = local_t2p_l548_ea772ff224_205._value if not local_t2p_l548_ea772ff224_205._state else local_t2p_l548_ea772ff224_205.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_213, True)
                else:
                    raise
        except BaseException as value_155:
            value_154 = value_155
        if not isinstance(value_154, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_154):
                    value_214 = local_t2p_l541_21c83f85b0_149
                    value_215 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_214, True)
            except BaseException as value_155:
                value_154 = value_155
        if value_154 is not None:
            raise value_154
        value_216 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l550_f2642d36b1_216 = value_216
        value_218 = local_t2p_l550_f2642d36b1_216
        value_219 = local_t2p_l528_c499f3437c_11
        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
        value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_218, "actions", value_220, True)
        value_222 = local_t2p_l550_f2642d36b1_216
        value_223 = local_t2p_l527_e0c5459c24_9
        value_224 = _Cell(value_223)
        def value_225(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_226 = capture0._value if not capture0._state else capture0.get()
                value_227 = _Cell(value_226)
                return value_225(value_227)
            return _Function(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3, invoke, clone, state._function_code(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3), (state, capture0,))
        value_228 = value_225(value_224)
        value_229 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getSnapshot", 0.0, "() => store.getSnapshot()", False, True, value_228, True)
        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_222, "getSnapshot", value_229, True)
        value_231 = local_t2p_l550_f2642d36b1_216
        value_232 = local_t2p_l527_e0c5459c24_9
        value_233 = _Cell(value_232)
        def value_234(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_235 = capture0._value if not capture0._state else capture0.get()
                value_236 = _Cell(value_235)
                return value_234(value_236)
            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5), (state, capture0,))
        value_237 = value_234(value_233)
        value_238 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "subscribe", 1.0, "(fn) => store.subscribe(fn)", False, True, value_237, True)
        value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_231, "subscribe", value_238, True)
        value_240 = local_t2p_l550_f2642d36b1_216
        value_241 = local_t2p_l527_e0c5459c24_9
        value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241, True)
        value_243 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_240, "store", value_242, True)
        value_244 = local_t2p_l550_f2642d36b1_216
        value_245 = local_t2p_l526_573d1a5220_7
        value_246 = _Cell(value_245)
        def value_247(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_248 = capture0._value if not capture0._state else capture0.get()
                value_249 = _Cell(value_248)
                return value_247(value_249)
            return _Function(unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4, invoke, clone, state._function_code(unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4), (state, capture0,))
        value_250 = value_247(value_246)
        value_251 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "clearPersisted", 0.0, "() => {\n\t\t\t\t\tif (persistKey === void 0 || typeof localStorage === \"undefined\") return;\n\t\t\t\t\ttry {\n\t\t\t\t\t\tlocalStorage.removeItem(persistKey);\n\t\t\t\t\t} catch (_storageUnavailable) {}\n\t\t\t\t}", False, True, value_250, True)
        value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_244, "clearPersisted", value_251, True)
        value_253 = local_t2p_l550_f2642d36b1_216
        value_254 = value_253
        raise _Return(value_254)
        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_255)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8 = False
def fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8(state, local_t2p_l592_8741627745_0, local_t2p_l593_49880a0aff_1, local_t2p_l594_2eb9e74e20_2, local_t2p_l595_702cd2a90c_3):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8, unit_0512a5b21d7f, unit_232313f05355, unit_36328be6458a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8503b917afb1, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l596_a29b823e1a_5 = value_5
        value_7 = local_t2p_l596_a29b823e1a_5
        value_8 = "defineProperties"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l597_1c17ea01e4_10 = value_10
        value_12 = local_t2p_l596_a29b823e1a_5
        value_13 = local_t2p_l597_1c17ea01e4_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l598_9c43c683aa_14 = value_14
        value_16 = local_t2p_l598_9c43c683aa_14
        value_17 = local_t2p_l596_a29b823e1a_5
        value_18 = local_t2p_l597_1c17ea01e4_10
        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l599_5709d435a3_19 = value_19
        value_21 = local_t2p_l599_5709d435a3_19
        value_22 = value_21
        value_23 = _Cell(value_22)
        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l600_fe6a3b0fe8_24 = value_24
        value_26 = local_t2p_l600_fe6a3b0fe8_24
        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l601_17bd24895f_27 = value_27
        value_29 = local_t2p_l601_17bd24895f_27
        value_30 = True
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "enumerable", value_31, True)
        value_33 = local_t2p_l601_17bd24895f_27
        def value_34():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_34()
            return _Function(unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f, invoke, clone, state._function_code(unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f), (state, ))
        value_35 = value_34()
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "() => createSnapshotStore", False, True, value_35, True)
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_33, "get", value_36, True)
        value_38 = local_t2p_l601_17bd24895f_27
        value_39 = value_38
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "createSnapshotStore", value_39, True)
        value_41 = local_t2p_l600_fe6a3b0fe8_24
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l602_35ad8f350d_42 = value_42
        value_44 = local_t2p_l602_35ad8f350d_42
        value_45 = True
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "enumerable", value_46, True)
        value_48 = local_t2p_l602_35ad8f350d_42
        def value_49():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9260e7c274(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_49()
            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9260e7c274, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9260e7c274), (state, ))
        value_50 = value_49()
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "() => defineStore", False, True, value_50, True)
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "get", value_51, True)
        value_53 = local_t2p_l602_35ad8f350d_42
        value_54 = value_53
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_41, "defineStore", value_54, True)
        value_56 = local_t2p_l600_fe6a3b0fe8_24
        value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l603_659002e41b_57 = value_57
        value_59 = local_t2p_l603_659002e41b_57
        value_60 = True
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
        value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_59, "enumerable", value_61, True)
        value_63 = local_t2p_l603_659002e41b_57
        def value_64():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_64()
            return _Function(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062, invoke, clone, state._function_code(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062), (state, ))
        value_65 = value_64()
        value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "() => notifySubscribers", False, True, value_65, True)
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_63, "get", value_66, True)
        value_68 = local_t2p_l603_659002e41b_57
        value_69 = value_68
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_56, "notifySubscribers", value_69, True)
        value_71 = local_t2p_l600_fe6a3b0fe8_24
        value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l604_5c73495b6a_72 = value_72
        value_74 = local_t2p_l604_5c73495b6a_72
        value_75 = True
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_74, "enumerable", value_76, True)
        value_78 = local_t2p_l604_5c73495b6a_72
        def value_79():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_7633315c7b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_79()
            return _Function(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_7633315c7b, invoke, clone, state._function_code(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_7633315c7b), (state, ))
        value_80 = value_79()
        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "() => shallowEqual", False, True, value_80, True)
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_78, "get", value_81, True)
        value_83 = local_t2p_l604_5c73495b6a_72
        value_84 = value_83
        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, "shallowEqual", value_84, True)
        value_86 = local_t2p_l600_fe6a3b0fe8_24
        value_87 = value_86
        value_88 = _Cell(value_87)
        value_89 = _Vector([value_23, value_88], 2)
        local_t2p_l605_f3210bc4db_89 = _Cell(value_89)
        value_91 = local_t2p_l605_f3210bc4db_89
        value_92 = value_91
        value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_92, True)
        value_94 = value_93
        return value_94
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_95
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_e_834b204a06 = False
def fn_packages_client_store_lib_index_js_t2p_e_834b204a06(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_e_834b204a06"
    global _linked_fn_packages_client_store_lib_index_js_t2p_e_834b204a06, unit_530bf66cb1b8, unit_73e301235121
    if not _linked_fn_packages_client_store_lib_index_js_t2p_e_834b204a06:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_store_lib_index_js_t2p_e_834b204a06 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8, invoke, clone, state._function_code(unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:936", "notifySubscribers", 2.0, "function notifySubscribers(listeners, label, ...args) {\n\tfor (const listener of [...listeners]) try {\n\t\tlistener(...args);\n\t} catch (error) {\n\t\tconsole.error(`${label} subscriber failed:`, error);\n\t}\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_e_059369cee1 = False
def fn_packages_client_store_lib_index_js_t2p_e_059369cee1(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_e_059369cee1"
    global _linked_fn_packages_client_store_lib_index_js_t2p_e_059369cee1, unit_150b0a3505e0
    if not _linked_fn_packages_client_store_lib_index_js_t2p_e_059369cee1:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        _linked_fn_packages_client_store_lib_index_js_t2p_e_059369cee1 = True
    _leaf_result = None
    value_1 = state.global_packages_client_store_lib_index_js____ds_7889e99493
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
