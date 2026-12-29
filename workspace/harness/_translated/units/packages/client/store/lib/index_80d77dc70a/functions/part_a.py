# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f = False
def fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f(state, local_t2p_l223_5ab93ccfa9_0, local_t2p_l224_cf6aece5de_1, local_t2p_l225_a8efe57cb0_2, local_t2p_l226_6c9e9c148d_3):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f, unit_36328be6458a, unit_c5fed1039dd5
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f = True
    with state._heap.frame(state, (local_t2p_l223_5ab93ccfa9_0, local_t2p_l224_cf6aece5de_1, local_t2p_l225_a8efe57cb0_2, local_t2p_l226_6c9e9c148d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l226_6c9e9c148d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l223_5ab93ccfa9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l224_cf6aece5de_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l226_6c9e9c148d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca = False
def fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca(state, local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1, local_t2p_l245_2dbae27358_2, local_t2p_l246_0cb76d6b74_3, local_t2p_l247_8ba40fafca_4, local_t2p_l248_babe08786a_5):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca = True
    with state._heap.frame(state, (local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1, local_t2p_l245_2dbae27358_2, local_t2p_l246_0cb76d6b74_3, local_t2p_l247_8ba40fafca_4, local_t2p_l248_babe08786a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l243_ca8ea9adc4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l244_a1c0e986e2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l248_babe08786a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l245_2dbae27358_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l246_0cb76d6b74_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_f_7b0202841b(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a = False
def fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, local_t2p_l252_8ef0626be3_3, local_t2p_l253_976a7ba71d_4, local_t2p_l254_9eb1c5a67d_5):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a = True
    with state._heap.frame(state, (local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, local_t2p_l252_8ef0626be3_3, local_t2p_l253_976a7ba71d_4, local_t2p_l254_9eb1c5a67d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l251_ee109d0e5e_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                if value_11:
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_12)
                        return value_12
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_13 = True
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                            local_t2p_l255_f3b5395029_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l255_f3b5395029_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l251_ee109d0e5e_2.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l255_f3b5395029_14
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_21 = local_t2p_l255_f3b5395029_14
                        value_22 = value_21
                    value_23 = _roots.keep(value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l250_56655f14ae_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(0.0)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("() => {\n\t\t\tscheduled = false;\n\t\t\tnotify();\n\t\t}")
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l249_fdaedc4341_0.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l251_ee109d0e5e_2.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        def value_39(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_40 = capture0.get()
                                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                                value_42 = _Cell(value_41)
                                value_43 = capture1.get()
                                value_44 = _Cell(value_43)
                                return value_39(value_42, value_44)
                            return _Function(fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca, invoke, clone, state._function_code(fn_packages_client_store_lib_index_js_t2p_c_00cf77eeca), (state, capture0, capture1,))
                        value_45 = _roots.keep(value_39(value_36, value_38))
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_30, value_31, value_32, value_33, value_34, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _roots.keep(_Vector([value_48], 1))
                        local_t2p_l256_f6bd75e590_49 = _roots.bind(_Cell(value_49))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l256_f6bd75e590_49)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("schedule")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(True)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_53, value_54, value_55)
                _stmt_stack[-1].append(value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_57)
                return value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644 = False
def fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3, local_t2p_l272_de3e04135b_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644 = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3, local_t2p_l272_de3e04135b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l268_7121389634_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l272_de3e04135b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l269_2fffba3d24_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l270_e75ef8568a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_4e6b867346(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817 = False
def fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817(state, local_t2p_l585_ac66cdd81c_0, local_t2p_l586_d888c7611e_1, local_t2p_l587_ef53ba7415_2):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817, unit_8503b917afb1, unit_8bbb157562b1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_store_lib_index_js_t2p_f_bb61e6b817 = True
    with state._heap.frame(state, (local_t2p_l585_ac66cdd81c_0, local_t2p_l586_d888c7611e_1, local_t2p_l587_ef53ba7415_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("packages_client_store_lib_index_js:1733")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("shallowEqual")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(2.0)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("function shallowEqual(a, b) {\n\tif (Object.is(a, b)) return true;\n\tif (typeof a !== \"object\" || a === null || typeof b !== \"object\" || b === null) return false;\n\tconst tag = Object.prototype.toString.call(a);\n\tif (tag === Object.prototype.toString.call(b)) {\n\t\tif (tag === \"[object Map]\") return mapsEqual(a, b);\n\t\tif (tag === \"[object Set]\") return setsEqual(a, b);\n\t}\n\tconst keys = Object.keys(a);\n\tif (keys.length !== Object.keys(b).length) return false;\n\treturn keys.every((key) => Object.hasOwn(b, key) && Object.is(Reflect.get(a, key), Reflect.get(b, key)));\n}")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_10()
                    return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_4, value_5, value_6, value_7, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
