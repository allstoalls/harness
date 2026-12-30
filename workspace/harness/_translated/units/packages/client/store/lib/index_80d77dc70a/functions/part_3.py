# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_defin_63ee73baa2 = False
def fn_packages_client_store_lib_index_js_defin_63ee73baa2(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_defin_63ee73baa2"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_3 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
    global _linked_fn_packages_client_store_lib_index_js_defin_63ee73baa2, unit_232313f05355, unit_7b3fe7ddb961, unit_839268397f24, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_defin_63ee73baa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_6 as unit_839268397f24
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_defin_63ee73baa2 = True
    try:
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l166_17780fbaaa_5 = value_5
        value_7 = local_t2p_l166_17780fbaaa_5
        value_8 = local_t2p_l165_e9f40e69ab_3
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, "spec", value_8, True)
        value_10 = local_t2p_l166_17780fbaaa_5
        value_11 = local_t2p_l165_e9f40e69ab_3
        value_12 = _Cell(value_11)
        def value_13(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_13(value_16)
            return _Function(unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0, invoke, clone, state._function_code(unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_93aac8f7f0), (state, capture0,))
        value_17 = value_13(value_12)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "create", 1.0, "create(scopeKey) {\n\t\t\tconst persistKey = decl.persist === void 0 ? void 0 : scopeKey === void 0 ? decl.persist : `${decl.persist}.${scopeKey}`;\n\t\t\tconst store = createSnapshotStore(decl.init(), persistKey !== void 0 ? { persist: { name: persistKey } } : void 0);\n\t\t\tconst actions = {};\n\t\t\tfor (const key of Object.keys(decl.actions)) {\n\t\t\t\tconst mutate = decl.actions[key];\n\t\t\t\tactions[key] = (...params) => {\n\t\t\t\t\tstore.update((draft) => {\n\t\t\t\t\t\tmutate(draft, ...params);\n\t\t\t\t\t});\n\t\t\t\t};\n\t\t\t}\n\t\t\treturn {\n\t\t\t\tactions,\n\t\t\t\tgetSnapshot: () => store.getSnapshot(),\n\t\t\t\tsubscribe: (fn) => store.subscribe(fn),\n\t\t\t\tstore,\n\t\t\t\tclearPersisted: () => {\n\t\t\t\t\tif (persistKey === void 0 || typeof localStorage === \"undefined\") return;\n\t\t\t\t\ttry {\n\t\t\t\t\t\tlocalStorage.removeItem(persistKey);\n\t\t\t\t\t} catch (_storageUnavailable) {}\n\t\t\t\t}\n\t\t\t};\n\t\t}", False, True, value_17, True)
        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, "create", value_18, True)
        value_20 = local_t2p_l166_17780fbaaa_5
        value_21 = value_20
        return value_21
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_7a30e6a5d5 = False
def fn_packages_client_store_lib_index_js_t2p_m_7a30e6a5d5(state) -> None:
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_7a30e6a5d5"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_7a30e6a5d5, unit_150b0a3505e0, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_7a30e6a5d5:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_t2p_m_7a30e6a5d5 = True
    try:
        value_1 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9 = False
def fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9, unit_014911dcc996
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        _linked_fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_store_lib_index_js_t2p_c_75e112c9be = False
def fn_packages_client_store_lib_index_js_t2p_c_75e112c9be(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_75e112c9be"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
        local_t2p_l178_3fae759af4_3 = local_t2p_l178_3fae759af4_3._value if not local_t2p_l178_3fae759af4_3._state else local_t2p_l178_3fae759af4_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_75e112c9be, unit_51fda80c043a, unit_870c0fcb16d1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_75e112c9be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_b as unit_870c0fcb16d1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_75e112c9be = True
    try:
        value_5 = local_t2p_l176_e12fe5541c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l178_3fae759af4_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l175_9a4619eb6b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l178_3fae759af4_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l178_3fae759af4_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_setsE_650b981e32(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f = False
def fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f(state, local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1, local_t2p_l275_13f950b6f8_2, local_t2p_l276_55f02fefb6_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f"
    if not _by_value:
        local_t2p_l273_599ca134c8_0 = local_t2p_l273_599ca134c8_0._value if not local_t2p_l273_599ca134c8_0._state else local_t2p_l273_599ca134c8_0.get()
        local_t2p_l274_814c01004e_1 = local_t2p_l274_814c01004e_1._value if not local_t2p_l274_814c01004e_1._state else local_t2p_l274_814c01004e_1.get()
        local_t2p_l276_55f02fefb6_3 = local_t2p_l276_55f02fefb6_3._value if not local_t2p_l276_55f02fefb6_3._state else local_t2p_l276_55f02fefb6_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f, unit_49228ae20139, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f = True
    try:
        value_5 = local_t2p_l274_814c01004e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l276_55f02fefb6_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l273_599ca134c8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l276_55f02fefb6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l276_55f02fefb6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_49228ae20139.fn_packages_client_store_lib_index_js_attac_bb8ace3b86(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0 = False
def fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0(state, local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, local_t2p_l370_2b87c65c33_2, local_t2p_l371_6ecd3c440e_3, local_t2p_l372_e9c71ca793_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0"
    if not _by_value:
        local_t2p_l368_362cc58a57_0 = local_t2p_l368_362cc58a57_0._value if not local_t2p_l368_362cc58a57_0._state else local_t2p_l368_362cc58a57_0.get()
        local_t2p_l369_94f30f14f9_1 = local_t2p_l369_94f30f14f9_1._value if not local_t2p_l369_94f30f14f9_1._state else local_t2p_l369_94f30f14f9_1.get()
        local_t2p_l370_2b87c65c33_2 = local_t2p_l370_2b87c65c33_2._value if not local_t2p_l370_2b87c65c33_2._state else local_t2p_l370_2b87c65c33_2.get()
        local_t2p_l372_e9c71ca793_4 = local_t2p_l372_e9c71ca793_4._value if not local_t2p_l372_e9c71ca793_4._state else local_t2p_l372_e9c71ca793_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0, unit_49228ae20139, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0 = True
    try:
        value_6 = local_t2p_l368_362cc58a57_0
        value_7 = local_t2p_l372_e9c71ca793_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l369_94f30f14f9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l370_2b87c65c33_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l372_e9c71ca793_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_f_305465d73b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437 = False
def fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2, local_t2p_l420_2323411c5e_3, local_t2p_l421_8683cd7679_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437"
    if not _by_value:
        local_t2p_l417_d86c330bbb_0 = local_t2p_l417_d86c330bbb_0._value if not local_t2p_l417_d86c330bbb_0._state else local_t2p_l417_d86c330bbb_0.get()
        local_t2p_l418_86f5d81ddc_1 = local_t2p_l418_86f5d81ddc_1._value if not local_t2p_l418_86f5d81ddc_1._state else local_t2p_l418_86f5d81ddc_1.get()
        local_t2p_l419_2e543eb58d_2 = local_t2p_l419_2e543eb58d_2._value if not local_t2p_l419_2e543eb58d_2._state else local_t2p_l419_2e543eb58d_2.get()
        local_t2p_l421_8683cd7679_4 = local_t2p_l421_8683cd7679_4._value if not local_t2p_l421_8683cd7679_4._state else local_t2p_l421_8683cd7679_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437, unit_51fda80c043a, unit_530bf66cb1b8
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        _linked_fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437 = True
    try:
        value_6 = local_t2p_l417_d86c330bbb_0
        value_7 = local_t2p_l421_8683cd7679_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l418_86f5d81ddc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l419_2e543eb58d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l421_8683cd7679_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_f_ef0d5588e4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_1369d4b87b = False
def fn_packages_client_store_lib_index_js_t2p_f_1369d4b87b(state, local_t2p_l462_8dbc4a143e_0, local_t2p_l463_04970c883d_1, local_t2p_l464_06b95a23fa_2, local_t2p_l465_674f3ec0aa_3, local_t2p_l466_b2a921a891_4, local_t2p_l467_77efe3b9a4_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_1369d4b87b"
    if not _by_value:
        local_t2p_l462_8dbc4a143e_0 = local_t2p_l462_8dbc4a143e_0._value if not local_t2p_l462_8dbc4a143e_0._state else local_t2p_l462_8dbc4a143e_0.get()
        local_t2p_l463_04970c883d_1 = local_t2p_l463_04970c883d_1._value if not local_t2p_l463_04970c883d_1._state else local_t2p_l463_04970c883d_1.get()
        local_t2p_l467_77efe3b9a4_5 = local_t2p_l467_77efe3b9a4_5._value if not local_t2p_l467_77efe3b9a4_5._state else local_t2p_l467_77efe3b9a4_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_1369d4b87b, unit_49228ae20139, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_1369d4b87b:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_1369d4b87b = True
    try:
        value_7 = local_t2p_l462_8dbc4a143e_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        local_t2p_l468_2160f67ed6_8 = value_8
        value_10 = local_t2p_l468_2160f67ed6_8
        value_11 = "update"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l469_aa49a37ac2_13 = value_13
        value_15 = local_t2p_l468_2160f67ed6_8
        value_16 = local_t2p_l469_aa49a37ac2_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l470_0dc2b312c2_17 = value_17
        value_19 = local_t2p_l470_0dc2b312c2_17
        value_20 = local_t2p_l468_2160f67ed6_8
        value_21 = local_t2p_l469_aa49a37ac2_13
        value_22 = local_t2p_l463_04970c883d_1
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l467_77efe3b9a4_5
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                return value_26(value_28, value_31)
            return _Function(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598, invoke, clone, state._function_code(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598), (state, capture0, capture1,))
        value_32 = value_26(value_23, value_25)
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(draft) => {\n\t\t\t\t\t\tmutate(draft, ...params);\n\t\t\t\t\t}", False, True, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l471_c83676c4ec_35 = _Cell(value_35)
        value_37 = local_t2p_l471_c83676c4ec_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_38, True)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b = False
def fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b(state, local_t2p_l472_0e053d156a_0, local_t2p_l473_c953517ffb_1, local_t2p_l474_1c07885d0b_2, local_t2p_l475_7e914a0058_3, local_t2p_l476_ffeb3cef7b_4, local_t2p_l477_c38470c0d3_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b"
    if not _by_value:
        local_t2p_l472_0e053d156a_0 = local_t2p_l472_0e053d156a_0._value if not local_t2p_l472_0e053d156a_0._state else local_t2p_l472_0e053d156a_0.get()
        local_t2p_l473_c953517ffb_1 = local_t2p_l473_c953517ffb_1._value if not local_t2p_l473_c953517ffb_1._state else local_t2p_l473_c953517ffb_1.get()
        local_t2p_l474_1c07885d0b_2 = local_t2p_l474_1c07885d0b_2._value if not local_t2p_l474_1c07885d0b_2._state else local_t2p_l474_1c07885d0b_2.get()
        local_t2p_l475_7e914a0058_3 = local_t2p_l475_7e914a0058_3._value if not local_t2p_l475_7e914a0058_3._state else local_t2p_l475_7e914a0058_3.get()
        local_t2p_l477_c38470c0d3_5 = local_t2p_l477_c38470c0d3_5._value if not local_t2p_l477_c38470c0d3_5._state else local_t2p_l477_c38470c0d3_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b = True
    try:
        value_7 = local_t2p_l472_0e053d156a_0
        value_8 = local_t2p_l473_c953517ffb_1
        value_9 = local_t2p_l477_c38470c0d3_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l474_1c07885d0b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l475_7e914a0058_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l477_c38470c0d3_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_15, 0.0, True)
        value_17 = fn_packages_client_store_lib_index_js_t2p_f_1369d4b87b(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value
