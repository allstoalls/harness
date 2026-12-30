# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f = False
def fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f(state, local_t2p_l223_5ab93ccfa9_0, local_t2p_l224_cf6aece5de_1, local_t2p_l225_a8efe57cb0_2, local_t2p_l226_6c9e9c148d_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f"
    if not _by_value:
        local_t2p_l223_5ab93ccfa9_0 = local_t2p_l223_5ab93ccfa9_0._value if not local_t2p_l223_5ab93ccfa9_0._state else local_t2p_l223_5ab93ccfa9_0.get()
        local_t2p_l224_cf6aece5de_1 = local_t2p_l224_cf6aece5de_1._value if not local_t2p_l224_cf6aece5de_1._state else local_t2p_l224_cf6aece5de_1.get()
        local_t2p_l226_6c9e9c148d_3 = local_t2p_l226_6c9e9c148d_3._value if not local_t2p_l226_6c9e9c148d_3._state else local_t2p_l226_6c9e9c148d_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f, unit_36328be6458a, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f = True
    try:
        value_5 = local_t2p_l226_6c9e9c148d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l223_5ab93ccfa9_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l224_cf6aece5de_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l226_6c9e9c148d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca = False
def fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca(state, local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1, local_t2p_l245_2dbae27358_2, local_t2p_l246_0cb76d6b74_3, local_t2p_l247_8ba40fafca_4, local_t2p_l248_babe08786a_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca"
    if not _by_value:
        local_t2p_l243_ca8ea9adc4_0 = local_t2p_l243_ca8ea9adc4_0._value if not local_t2p_l243_ca8ea9adc4_0._state else local_t2p_l243_ca8ea9adc4_0.get()
        local_t2p_l244_a1c0e986e2_1 = local_t2p_l244_a1c0e986e2_1._value if not local_t2p_l244_a1c0e986e2_1._state else local_t2p_l244_a1c0e986e2_1.get()
        local_t2p_l245_2dbae27358_2 = local_t2p_l245_2dbae27358_2._value if not local_t2p_l245_2dbae27358_2._state else local_t2p_l245_2dbae27358_2.get()
        local_t2p_l246_0cb76d6b74_3 = local_t2p_l246_0cb76d6b74_3._value if not local_t2p_l246_0cb76d6b74_3._state else local_t2p_l246_0cb76d6b74_3.get()
        local_t2p_l248_babe08786a_5 = local_t2p_l248_babe08786a_5._value if not local_t2p_l248_babe08786a_5._state else local_t2p_l248_babe08786a_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca = True
    try:
        value_7 = local_t2p_l243_ca8ea9adc4_0
        value_8 = local_t2p_l244_a1c0e986e2_1
        value_9 = local_t2p_l248_babe08786a_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l245_2dbae27358_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l246_0cb76d6b74_3
        value_14 = _Cell(value_13)
        value_15 = unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_f_7b0202841b(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a = False
def fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, local_t2p_l252_8ef0626be3_3, local_t2p_l253_976a7ba71d_4, local_t2p_l254_9eb1c5a67d_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a"
    if not _by_value:
        local_t2p_l249_fdaedc4341_0 = local_t2p_l249_fdaedc4341_0._value if not local_t2p_l249_fdaedc4341_0._state else local_t2p_l249_fdaedc4341_0.get()
        local_t2p_l250_56655f14ae_1 = local_t2p_l250_56655f14ae_1._value if not local_t2p_l250_56655f14ae_1._state else local_t2p_l250_56655f14ae_1.get()
        local_t2p_l251_ee109d0e5e_2 = local_t2p_l251_ee109d0e5e_2._value if not local_t2p_l251_ee109d0e5e_2._state else local_t2p_l251_ee109d0e5e_2.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a = True
    try:
        value_7 = local_t2p_l251_ee109d0e5e_2
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_10
        else:
            pass
        value_11 = True
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        local_t2p_l255_f3b5395029_12 = value_12
        value_14 = local_t2p_l251_ee109d0e5e_2
        value_15 = local_t2p_l255_f3b5395029_12
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_15, True)
        value_17 = local_t2p_l255_f3b5395029_12
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l250_56655f14ae_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = local_t2p_l249_fdaedc4341_0
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l251_ee109d0e5e_2
        value_26 = _Cell(value_25)
        def value_27(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                value_30 = _Cell(value_29)
                value_31 = capture1._value if not capture1._state else capture1.get()
                value_32 = _Cell(value_31)
                return value_27(value_30, value_32)
            return _Function(fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca, invoke, clone, state._function_code(fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca), (state, capture0, capture1,))
        value_33 = value_27(value_24, value_26)
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n\t\t\tscheduled = false;\n\t\t\tnotify();\n\t\t}", False, True, value_33, True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l256_f6bd75e590_36 = _Cell(value_36)
        value_38 = local_t2p_l256_f6bd75e590_36
        value_39 = value_38
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_39, "schedule", True, True)
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644 = False
def fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3, local_t2p_l272_de3e04135b_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644"
    if not _by_value:
        local_t2p_l268_7121389634_0 = local_t2p_l268_7121389634_0._value if not local_t2p_l268_7121389634_0._state else local_t2p_l268_7121389634_0.get()
        local_t2p_l269_2fffba3d24_1 = local_t2p_l269_2fffba3d24_1._value if not local_t2p_l269_2fffba3d24_1._state else local_t2p_l269_2fffba3d24_1.get()
        local_t2p_l270_e75ef8568a_2 = local_t2p_l270_e75ef8568a_2._value if not local_t2p_l270_e75ef8568a_2._state else local_t2p_l270_e75ef8568a_2.get()
        local_t2p_l272_de3e04135b_4 = local_t2p_l272_de3e04135b_4._value if not local_t2p_l272_de3e04135b_4._state else local_t2p_l272_de3e04135b_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644 = True
    try:
        value_6 = local_t2p_l268_7121389634_0
        value_7 = local_t2p_l272_de3e04135b_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l269_2fffba3d24_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l270_e75ef8568a_2
        value_12 = _Cell(value_11)
        value_13 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_4e6b867346(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817 = False
def fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817(state, local_t2p_l585_ac66cdd81c_0, local_t2p_l586_d888c7611e_1, local_t2p_l587_ef53ba7415_2):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817, unit_73e301235121, unit_8503b917afb1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        _linked_fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817 = True
    try:
        def value_4():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_4()
            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0), (state, ))
        value_5 = value_4()
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:1733", "shallowEqual", 2.0, "function shallowEqual(a, b) {\n\tif (Object.is(a, b)) return true;\n\tif (typeof a !== \"object\" || a === null || typeof b !== \"object\" || b === null) return false;\n\tconst tag = Object.prototype.toString.call(a);\n\tif (tag === Object.prototype.toString.call(b)) {\n\t\tif (tag === \"[object Map]\") return mapsEqual(a, b);\n\t\tif (tag === \"[object Set]\") return setsEqual(a, b);\n\t}\n\tconst keys = Object.keys(a);\n\tif (keys.length !== Object.keys(b).length) return false;\n\treturn keys.every((key) => Object.hasOwn(b, key) && Object.is(Reflect.get(a, key), Reflect.get(b, key)));\n}", True, True, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value
