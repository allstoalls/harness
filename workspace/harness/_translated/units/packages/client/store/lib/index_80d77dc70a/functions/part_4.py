# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4 = False
def fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4(state, local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4"
    if not _by_value:
        local_t2p_l515_5a7553e71f_0 = local_t2p_l515_5a7553e71f_0._value if not local_t2p_l515_5a7553e71f_0._state else local_t2p_l515_5a7553e71f_0.get()
        local_t2p_l516_ae30b01bc5_1 = local_t2p_l516_ae30b01bc5_1._value if not local_t2p_l516_ae30b01bc5_1._state else local_t2p_l516_ae30b01bc5_1.get()
        local_t2p_l517_0d317d136f_2 = local_t2p_l517_0d317d136f_2._value if not local_t2p_l517_0d317d136f_2._state else local_t2p_l517_0d317d136f_2.get()
        local_t2p_l519_8cffd8b1b1_4 = local_t2p_l519_8cffd8b1b1_4._value if not local_t2p_l519_8cffd8b1b1_4._state else local_t2p_l519_8cffd8b1b1_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4 = True
    try:
        value_6 = local_t2p_l515_5a7553e71f_0
        value_7 = local_t2p_l519_8cffd8b1b1_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l516_ae30b01bc5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l517_0d317d136f_2
        value_12 = _Cell(value_11)
        value_13 = unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_f_0a05ff8ae4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_8706fbcdbe = False
def fn_packages_client_store_lib_index_js_t2p_f_8706fbcdbe(state, local_t2p_l567_87123bd059_0, local_t2p_l568_4d938ee070_1, local_t2p_l569_e4066fede4_2):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_8706fbcdbe"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_8706fbcdbe, unit_1e37e264b315, unit_73e301235121
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_8706fbcdbe:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_5 as unit_1e37e264b315
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_store_lib_index_js_t2p_f_8706fbcdbe = True
    try:
        def value_4():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_4()
            return _Function(unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa, invoke, clone, state._function_code(unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa), (state, ))
        value_5 = value_4()
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:6446", "defineStore", 1.0, "function defineStore(decl) {\n\treturn {\n\t\tspec: decl,\n\t\tcreate(scopeKey) {\n\t\t\tconst persistKey = decl.persist === void 0 ? void 0 : scopeKey === void 0 ? decl.persist : `${decl.persist}.${scopeKey}`;\n\t\t\tconst store = createSnapshotStore(decl.init(), persistKey !== void 0 ? { persist: { name: persistKey } } : void 0);\n\t\t\tconst actions = {};\n\t\t\tfor (const key of Object.keys(decl.actions)) {\n\t\t\t\tconst mutate = decl.actions[key];\n\t\t\t\tactions[key] = (...params) => {\n\t\t\t\t\tstore.update((draft) => {\n\t\t\t\t\t\tmutate(draft, ...params);\n\t\t\t\t\t});\n\t\t\t\t};\n\t\t\t}\n\t\t\treturn {\n\t\t\t\tactions,\n\t\t\t\tgetSnapshot: () => store.getSnapshot(),\n\t\t\t\tsubscribe: (fn) => store.subscribe(fn),\n\t\t\t\tstore,\n\t\t\t\tclearPersisted: () => {\n\t\t\t\t\tif (persistKey === void 0 || typeof localStorage === \"undefined\") return;\n\t\t\t\t\ttry {\n\t\t\t\t\t\tlocalStorage.removeItem(persistKey);\n\t\t\t\t\t} catch (_storageUnavailable) {}\n\t\t\t\t}\n\t\t\t};\n\t\t}\n\t};\n}", True, True, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_4715d82bf7 = False
def fn_packages_client_store_lib_index_js_t2p_f_4715d82bf7(state, local_t2p_l574_0796ad2be3_0, local_t2p_l575_47f4bb310b_1, local_t2p_l576_40d0b7954d_2):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_4715d82bf7"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_4715d82bf7, unit_530bf66cb1b8, unit_73e301235121
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_4715d82bf7:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_store_lib_index_js_t2p_f_4715d82bf7 = True
    try:
        def value_4():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_4()
            return _Function(unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8, invoke, clone, state._function_code(unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8), (state, ))
        value_5 = value_4()
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:936", "notifySubscribers", 2.0, "function notifySubscribers(listeners, label, ...args) {\n\tfor (const listener of [...listeners]) try {\n\t\tlistener(...args);\n\t} catch (error) {\n\t\tconsole.error(`${label} subscriber failed:`, error);\n\t}\n}", True, True, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value
