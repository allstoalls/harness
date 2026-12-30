# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_boot_1_script_src_mjs_t2p_module_exports_dc70248a9d(state):
    "Generated function: fn_boot_1_script_src_mjs_t2p_module_exports_dc70248a9d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l9_48b1474cb7_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l9_48b1474cb7_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_506____8624de5c67 = False
def fn_boot_1_script_src_mjs_t2p_fn_506____8624de5c67(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, local_t2p_l16_0ee134e0ea_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_506____8624de5c67"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_506____8624de5c67, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_506____8624de5c67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_506____8624de5c67 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4, local_t2p_l16_0ee134e0ea_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l16_0ee134e0ea_5.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_8)
                        value_10 = value_9
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "string"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l17_abcbcd630c_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_18)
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
                    value_20 = local_t2p_l17_abcbcd630c_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_21)
                    if value_22:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_24 = _Cell("Object")
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(True)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l18_8601e4b9fd_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_26)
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
                                value_28 = local_t2p_l18_8601e4b9fd_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "hasOwn"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l19_4c1a73dcb3_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_33)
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
                                value_35 = local_t2p_l18_8601e4b9fd_26
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l19_4c1a73dcb3_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l20_414de710bd_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l20_414de710bd_39)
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
                            value_41 = local_t2p_l20_414de710bd_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l18_8601e4b9fd_26
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l19_4c1a73dcb3_33
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l11_3de17e38ad_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l16_0ee134e0ea_5.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _roots.keep(_Vector([value_50, value_52], 2))
                                    local_t2p_l21_5df930dc86_53 = _roots.bind(_Cell(value_53))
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
                                value_55 = _roots.keep(local_t2p_l21_5df930dc86_53)
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = value_58
                        value_23 = value_59
                    else:
                        value_60 = local_t2p_l17_abcbcd630c_18
                        value_23 = value_60
                    value_61 = _roots.keep(value_23)
                _roots.operands[0].append(value_61)
                return value_61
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_2298____d295e514cb = False
def fn_boot_1_script_src_mjs_t2p_call_2298____d295e514cb(state, local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, local_t2p_l380_2a14d53fa9_3, local_t2p_l381_1f63369ed3_4, local_t2p_l382_eec980ca0d_5, local_t2p_l383_c3ad26a57c_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_2298____d295e514cb"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_2298____d295e514cb, unit_a1c2deaa9dde, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_2298____d295e514cb:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_2298____d295e514cb = True
    with state._heap.frame(state, (local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, local_t2p_l380_2a14d53fa9_3, local_t2p_l381_1f63369ed3_4, local_t2p_l382_eec980ca0d_5, local_t2p_l383_c3ad26a57c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l377_3c3776ac74_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l378_4cbf8bf8ea_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l379_bc5cb47596_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l383_c3ad26a57c_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l380_2a14d53fa9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l381_1f63369ed3_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l382_eec980ca0d_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l383_c3ad26a57c_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_fn_2298____07ed192b30(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3 = False
def fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3(state, local_t2p_l466_b2a921a891_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3 = True
    with state._heap.frame(state, (local_t2p_l466_b2a921a891_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l466_b2a921a891_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_45ddcf3340 = False
def fn_boot_1_script_src_mjs_t2p_async_10590_10_45ddcf3340(state, local_t2p_l467_77efe3b9a4_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_10590_10_45ddcf3340"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_45ddcf3340, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_45ddcf3340:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_45ddcf3340 = True
    with state._heap.frame(state, (local_t2p_l467_77efe3b9a4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l467_77efe3b9a4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("entry_10609")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = "fiber"
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_6, value_9, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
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
                value_14 = local_t2p_l467_77efe3b9a4_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0):
                        return fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_10590_10_6423239cb3), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_18)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_eee05d30e5 = False
def fn_boot_1_script_src_mjs_t2p_async_10590_10_eee05d30e5(state, local_t2p_l480_3616a0eccc_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_10590_10_eee05d30e5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_eee05d30e5, unit_06e791b0c2d8, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_eee05d30e5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_eee05d30e5 = True
    with state._heap.frame(state, (local_t2p_l480_3616a0eccc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l480_3616a0eccc_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l480_3616a0eccc_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("fiber_10622")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("runtime")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_11)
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
                value_13 = local_t2p_l480_3616a0eccc_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke(argument0):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_10590_10_0c1d3ed3e7(state, _Cell(argument0))
                    def clone():
                        return value_15()
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_10590_10_0c1d3ed3e7, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_10590_10_0c1d3ed3e7), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_17)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_21069____e646ad2de9 = False
def fn_boot_1_script_src_mjs_t2p_call_21069____e646ad2de9(state, local_t2p_l635_82f0ee5a18_0, local_t2p_l636_6650c94c34_1, local_t2p_l637_47b830c661_2, local_t2p_l638_6444e06f1d_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_21069____e646ad2de9"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_21069____e646ad2de9, unit_35b2ee1751ba, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_21069____e646ad2de9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_21069____e646ad2de9 = True
    with state._heap.frame(state, (local_t2p_l635_82f0ee5a18_0, local_t2p_l636_6650c94c34_1, local_t2p_l637_47b830c661_2, local_t2p_l638_6444e06f1d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l638_6444e06f1d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l635_82f0ee5a18_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l636_6650c94c34_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l637_47b830c661_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l638_6444e06f1d_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l638_6444e06f1d_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_fn_21069____0b2ea8bd9c(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_21752____5e93869805 = False
def fn_boot_1_script_src_mjs_t2p_fn_21752____5e93869805(state, local_t2p_l678_6c87c6a3ff_0, local_t2p_l679_59386d15de_1, local_t2p_l680_60d4bff0cf_2, local_t2p_l681_68a5fc9c41_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_21752____5e93869805"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_21752____5e93869805, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_21752____5e93869805:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_21752____5e93869805 = True
    with state._heap.frame(state, (local_t2p_l678_6c87c6a3ff_0, local_t2p_l679_59386d15de_1, local_t2p_l680_60d4bff0cf_2, local_t2p_l681_68a5fc9c41_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l681_68a5fc9c41_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l682_ba80ab6d2f_7 = _roots.bind(_Cell(value_7))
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l683_80b808841d_8 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_10 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_12 = local_t2p_l682_ba80ab6d2f_7.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_13, value_14)
                                    _stmt_stack[-1].append(value_15)
                                    local_t2p_l683_80b808841d_8.value = value_15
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
                            except _Thrown as value_11:
                                if value_11.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l684_6b13b4dad6_15 = _roots.bind(_Cell(value_11.value))
                                        with _roots.heap.statement_context:
                                            value_17 = None
                                            try:
                                                try:
                                                    def value_19():
                                                        with _roots.heap.statement_context:
                                                            value_20 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_22 = local_t2p_l682_ba80ab6d2f_7.get()
                                                                        _stmt_stack[-1].append(value_22)
                                                                        value_23 = _Cell(value_22)
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_23)
                                                                except _Thrown as value_21:
                                                                    if value_21.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l685_bed57af6b0_24 = _roots.bind(_Cell(value_21.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_21:
                                                                value_20 = value_21
                                                            if not isinstance(value_20, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_20):
                                                                        pass
                                                                except BaseException as value_21:
                                                                    value_20 = value_21
                                                            if value_20 is not None:
                                                                raise value_20
                                                    value_19()
                                                except _Thrown as value_18:
                                                    if value_18.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l686_92366ffb5a_25 = _roots.bind(_Cell(value_18.value))
                                                    else:
                                                        raise
                                            except BaseException as value_18:
                                                value_17 = value_18
                                            if not isinstance(value_17, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_17):
                                                        pass
                                                except BaseException as value_18:
                                                    value_17 = value_18
                                            if value_17 is not None:
                                                raise value_17
                                        _stmt_stack.append([])
                                        try:
                                            value_27 = local_t2p_l684_6b13b4dad6_15.get()
                                            _stmt_stack[-1].append(value_27)
                                            raise _Thrown("_exception_e18b50ad06c684", value_27, True)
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
                                else:
                                    raise
                        except BaseException as value_11:
                            value_10 = value_11
                        if not isinstance(value_10, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_10):
                                    pass
                            except BaseException as value_11:
                                value_10 = value_11
                        if value_10 is not None:
                            raise value_10
                    value_28 = local_t2p_l683_80b808841d_8.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                local_t2p_l687_bc56bf406b_29 = value_29
                _roots.scopes[-1].append(local_t2p_l687_bc56bf406b_29)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l688_493fa9e565_30 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_32 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l682_ba80ab6d2f_7.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l688_493fa9e565_30.value = value_37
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
                            except _Thrown as value_33:
                                if value_33.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l689_b1b645e8d3_37 = _roots.bind(_Cell(value_33.value))
                                        with _roots.heap.statement_context:
                                            value_39 = None
                                            try:
                                                try:
                                                    def value_41():
                                                        with _roots.heap.statement_context:
                                                            value_42 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_44 = local_t2p_l682_ba80ab6d2f_7.get()
                                                                        _stmt_stack[-1].append(value_44)
                                                                        value_45 = _Cell(value_44)
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_45)
                                                                except _Thrown as value_43:
                                                                    if value_43.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l690_e5fb00f723_46 = _roots.bind(_Cell(value_43.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_43:
                                                                value_42 = value_43
                                                            if not isinstance(value_42, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_42):
                                                                        pass
                                                                except BaseException as value_43:
                                                                    value_42 = value_43
                                                            if value_42 is not None:
                                                                raise value_42
                                                    value_41()
                                                except _Thrown as value_40:
                                                    if value_40.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l691_23161ab220_47 = _roots.bind(_Cell(value_40.value))
                                                    else:
                                                        raise
                                            except BaseException as value_40:
                                                value_39 = value_40
                                            if not isinstance(value_39, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_39):
                                                        pass
                                                except BaseException as value_40:
                                                    value_39 = value_40
                                            if value_39 is not None:
                                                raise value_39
                                        _stmt_stack.append([])
                                        try:
                                            value_49 = local_t2p_l689_b1b645e8d3_37.get()
                                            _stmt_stack[-1].append(value_49)
                                            raise _Thrown("_exception_e18b50ad06c684", value_49, True)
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
                                else:
                                    raise
                        except BaseException as value_33:
                            value_32 = value_33
                        if not isinstance(value_32, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_32):
                                    pass
                            except BaseException as value_33:
                                value_32 = value_33
                        if value_32 is not None:
                            raise value_32
                    value_50 = local_t2p_l688_493fa9e565_30.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                local_t2p_l692_134db50d7d_51 = value_51
                _roots.scopes[-1].append(local_t2p_l692_134db50d7d_51)
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l682_ba80ab6d2f_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(2.0)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_54, value_55)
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
                value_57 = local_t2p_l692_134db50d7d_51
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = 1.0
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_58, value_61)
                value_63 = value_62
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                if value_66:
                    value_68 = local_t2p_l687_bc56bf406b_29
                    value_67 = value_68
                else:
                    value_69 = ""
                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                    _stmt_stack[-1].append(value_70)
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l687_bc56bf406b_29
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_71, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = " ("
                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                    _stmt_stack[-1].append(value_79)
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l692_134db50d7d_51
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = " attempts)"
                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_84, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_80, value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_77, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_67 = value_92
                raise _Return(value_67)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_21834____4a262bb1e9 = False
def fn_boot_1_script_src_mjs_t2p_call_21834____4a262bb1e9(state, local_t2p_l751_0ff01b33b6_0, local_t2p_l752_f592c34038_1, local_t2p_l753_373fe7cb50_2, local_t2p_l754_13cbea76dc_3, local_t2p_l755_ee96717f92_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_21834____4a262bb1e9"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_21834____4a262bb1e9, unit_72981a21d3ff, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_21834____4a262bb1e9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_21834____4a262bb1e9 = True
    with state._heap.frame(state, (local_t2p_l751_0ff01b33b6_0, local_t2p_l752_f592c34038_1, local_t2p_l753_373fe7cb50_2, local_t2p_l754_13cbea76dc_3, local_t2p_l755_ee96717f92_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l751_0ff01b33b6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l755_ee96717f92_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l752_f592c34038_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l753_373fe7cb50_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l754_13cbea76dc_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l755_ee96717f92_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_fn_21834____1c86713163(state, value_7, value_9, value_11, value_13, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8 = False
def fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8(state, local_t2p_l799_63244c57b8_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8, unit_8312887ac02f, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_efc81b28c8 = True
    with state._heap.frame(state, (local_t2p_l799_63244c57b8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l799_63244c57b8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l799_63244c57b8_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("(intermediate value) is not iterable")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_7, value_8)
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
                value_10 = local_t2p_l799_63244c57b8_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_22255_22_f1bb88d6e2), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d = False
def fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d(state, local_t2p_l949_8b2ab5495f_0, local_t2p_l950_7de07bd2bf_1, local_t2p_l951_11288e5c97_2, local_t2p_l952_472874aa9d_3, local_t2p_l953_200146000a_4, local_t2p_l954_f29885f9c6_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d, unit_35b2ee1751ba, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d = True
    with state._heap.frame(state, (local_t2p_l949_8b2ab5495f_0, local_t2p_l950_7de07bd2bf_1, local_t2p_l951_11288e5c97_2, local_t2p_l952_472874aa9d_3, local_t2p_l953_200146000a_4, local_t2p_l954_f29885f9c6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l949_8b2ab5495f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l950_7de07bd2bf_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l954_f29885f9c6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l951_11288e5c97_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l952_472874aa9d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l954_f29885f9c6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_fn_7228____5bd89c2094(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_boot_1_script_src_mjs_t2p_method_7324____9bee6af702 = False
def fn_boot_1_script_src_mjs_t2p_method_7324____9bee6af702(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_7324____9bee6af702"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_7324____9bee6af702, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_7324____9bee6af702:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_method_7324____9bee6af702 = True
    with state._heap.frame(state, (local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l957_c869e195b8_2.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("closed")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                        value_11 = not (value_10)
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l959_2bb5b029e5_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l959_2bb5b029e5_13)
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
                    value_15 = local_t2p_l959_2bb5b029e5_13
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                    if value_17:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l957_c869e195b8_2.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell("places")
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l960_822107ecc4_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l960_822107ecc4_22)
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
                                value_24 = local_t2p_l960_822107ecc4_22
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = "has"
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_25, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l961_2d46d8b4ae_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l961_2d46d8b4ae_29)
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
                                value_31 = local_t2p_l960_822107ecc4_22
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l961_2d46d8b4ae_29
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l962_0bd80b9ec5_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l962_0bd80b9ec5_35)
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
                            value_37 = local_t2p_l962_0bd80b9ec5_35
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l960_822107ecc4_22
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l961_2d46d8b4ae_29
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                try:
                                    value_43 = local_t2p_l958_98f1915cd5_3.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = _Vector([value_44], 1)
                                    local_t2p_l963_56f6105e34_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_47 = _roots.keep(local_t2p_l963_56f6105e34_45)
                                value_48 = value_47
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_38, value_40, value_42, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = value_50
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                        value_54 = not (value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_18 = value_56
                    else:
                        value_57 = local_t2p_l959_2bb5b029e5_13
                        value_18 = value_57
                    value_58 = _roots.keep(value_18)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l957_c869e195b8_2.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell("places")
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                                _stmt_stack[-1].append(value_64)
                                local_t2p_l964_7a71a6f838_64 = value_64
                                _roots.scopes[-1].append(local_t2p_l964_7a71a6f838_64)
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
                                value_66 = local_t2p_l964_7a71a6f838_64
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = "set"
                                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                                _stmt_stack[-1].append(value_71)
                                local_t2p_l965_1be1a4cd78_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l965_1be1a4cd78_71)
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
                                value_73 = local_t2p_l964_7a71a6f838_64
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l965_1be1a4cd78_71
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                                _stmt_stack[-1].append(value_77)
                                local_t2p_l966_8e3c83d514_77 = value_77
                                _roots.scopes[-1].append(local_t2p_l966_8e3c83d514_77)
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
                            value_79 = local_t2p_l966_8e3c83d514_77
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l964_7a71a6f838_64
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l965_1be1a4cd78_71
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            with _roots.heap.scope_context:
                                try:
                                    value_85 = local_t2p_l958_98f1915cd5_3.get()
                                    value_86 = _Cell(value_85)
                                    value_87 = "main"
                                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                    value_89 = _Cell(value_88)
                                    value_90 = _Vector([value_86, value_89], 2)
                                    local_t2p_l967_d5ebaad8cd_90 = _roots.bind(_Cell(value_90))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_92 = _roots.keep(local_t2p_l967_d5ebaad8cd_90)
                                value_93 = value_92
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = value_95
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
            try:
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_97)
                return value_97
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_774_81e6fa0396 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_774_81e6fa0396(state, local_t2p_l994_e408dcbc06_0, local_t2p_l995_e0740b51c7_1, local_t2p_l996_fe74c5e2ac_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_774_81e6fa0396"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_774_81e6fa0396, unit_4546ae49b926, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_774_81e6fa0396:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_774_81e6fa0396 = True
    with state._heap.frame(state, (local_t2p_l994_e408dcbc06_0, local_t2p_l995_e0740b51c7_1, local_t2p_l996_fe74c5e2ac_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l996_fe74c5e2ac_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:7692:7743:head")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l997_2b492acdb8_7 = value_7
                _roots.scopes[-1].append(local_t2p_l997_2b492acdb8_7)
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
                value_9 = local_t2p_l997_2b492acdb8_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "execute"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l998_cf72a4614e_14 = value_14
                _roots.scopes[-1].append(local_t2p_l998_cf72a4614e_14)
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
                value_16 = local_t2p_l997_2b492acdb8_7
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l998_cf72a4614e_14
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l999_3cd42adecc_20 = value_20
                _roots.scopes[-1].append(local_t2p_l999_3cd42adecc_20)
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
                value_22 = local_t2p_l996_fe74c5e2ac_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("@t2:async:7743:7751:property")
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l998_cf72a4614e_14
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_23, value_24, value_26)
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
                value_28 = local_t2p_l996_fe74c5e2ac_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("@t2:async:7743:7751:result")
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l999_3cd42adecc_20
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_29, value_30, value_32)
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
                value_34 = local_t2p_l996_fe74c5e2ac_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l994_e408dcbc06_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l995_e0740b51c7_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1):
                    def invoke(argument2):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        return value_40(value_42, value_44)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10), (state, capture0, capture1,))
                value_45 = _roots.keep(value_40(value_37, value_39))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_46)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7 = False
def fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7(state, local_t2p_l1178_c094519707_0, local_t2p_l1179_e093c216ba_1, local_t2p_l1180_69ee3a64e9_2, local_t2p_l1181_a60fc97425_3, local_t2p_l1182_251035fd7c_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7, unit_75a536f41d06, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7 = True
    with state._heap.frame(state, (local_t2p_l1178_c094519707_0, local_t2p_l1179_e093c216ba_1, local_t2p_l1180_69ee3a64e9_2, local_t2p_l1181_a60fc97425_3, local_t2p_l1182_251035fd7c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1178_c094519707_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1182_251035fd7c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1179_e093c216ba_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1180_69ee3a64e9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1182_251035fd7c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_fn_8122____13efbf8eb6(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_8019____395db22eca = False
def fn_boot_1_script_src_mjs_t2p_fn_8019____395db22eca(state, local_t2p_l1225_5f46dc2204_0, local_t2p_l1226_e7e65226d2_1, local_t2p_l1227_ef2c531b43_2, local_t2p_l1228_8a8582b8d4_3, local_t2p_l1229_d26f282504_4, local_t2p_l1230_61b738fa33_5, local_t2p_l1231_ab187d4a51_6, local_t2p_l1232_a20fc405fc_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_8019____395db22eca"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_8019____395db22eca, unit_06e791b0c2d8, unit_2a1fc5025fbf, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f68633390839, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_8019____395db22eca:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_8019____395db22eca = True
    with state._heap.frame(state, (local_t2p_l1225_5f46dc2204_0, local_t2p_l1226_e7e65226d2_1, local_t2p_l1227_ef2c531b43_2, local_t2p_l1228_8a8582b8d4_3, local_t2p_l1229_d26f282504_4, local_t2p_l1230_61b738fa33_5, local_t2p_l1231_ab187d4a51_6, local_t2p_l1232_a20fc405fc_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("disposal")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1233_02930c609c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1233_02930c609c_11)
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
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1228_8a8582b8d4_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1234_31d2410eb2_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1234_31d2410eb2_15)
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
                        value_17 = local_t2p_l1234_31d2410eb2_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "abort"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1235_32a929953e_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1235_32a929953e_22)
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
                        value_24 = local_t2p_l1234_31d2410eb2_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1235_32a929953e_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1236_b2972e2f1a_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1236_b2972e2f1a_28)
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
                    value_30 = local_t2p_l1236_b2972e2f1a_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1234_31d2410eb2_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l1235_32a929953e_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = _Cell("Error")
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            with _roots.heap.scope_context:
                                try:
                                    value_40 = "client-modules: package iframe closed"
                                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                    value_42 = _Cell(value_41)
                                    value_43 = _Vector([value_42], 1)
                                    local_t2p_l1237_51684aa8a9_43 = _roots.bind(_Cell(value_43))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = _roots.keep(local_t2p_l1237_51684aa8a9_43)
                                value_46 = value_45
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_39, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l1238_cfe46f1cdd_50 = _roots.bind(_Cell(value_50))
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
                        value_52 = _roots.keep(local_t2p_l1238_cfe46f1cdd_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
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
                value_57 = local_t2p_l1233_02930c609c_11
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l1229_d26f282504_4.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l1239_e2d518f83b_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l1239_e2d518f83b_61)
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
                        value_63 = local_t2p_l1239_e2d518f83b_61
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = "then"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l1240_56958605a0_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l1240_56958605a0_68)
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
                        value_70 = local_t2p_l1239_e2d518f83b_61
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l1240_56958605a0_68
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l1241_07ee27cf61_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l1241_07ee27cf61_74)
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
                    value_76 = local_t2p_l1241_07ee27cf61_74
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l1239_e2d518f83b_61
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l1240_56958605a0_68
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_82 = _Cell("")
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(1.0)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell("realm=>realm.dispose()")
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(False)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(True)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l1225_5f46dc2204_0.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            def value_89(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_90 = capture0.get()
                                    value_91 = _Cell(value_90)
                                    return value_89(value_91)
                                return _Function(fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_call_8122____18118309d7), (state, capture0,))
                            value_92 = _roots.keep(value_89(value_88))
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_82, value_83, value_84, value_85, value_86, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell("")
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(0.0)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell("()=>{}")
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(False)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(True)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l1225_5f46dc2204_0.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            def value_103(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_8145____2edcb1c0a4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_104 = capture0.get()
                                    value_105 = _Cell(value_104)
                                    return value_103(value_105)
                                return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_8145____2edcb1c0a4, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_call_8145____2edcb1c0a4), (state, capture0,))
                            value_106 = _roots.keep(value_103(value_102))
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_96, value_97, value_98, value_99, value_100, value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _roots.keep(_Vector([value_95, value_109], 2))
                            local_t2p_l1242_d079ed5c2a_110 = _roots.bind(_Cell(value_110))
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
                        value_112 = _roots.keep(local_t2p_l1242_d079ed5c2a_110)
                        value_113 = value_112
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = value_115
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_117)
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
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l1226_e7e65226d2_1.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell("disposals")
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                        _stmt_stack[-1].append(value_122)
                        local_t2p_l1243_5b54c06045_122 = value_122
                        _roots.scopes[-1].append(local_t2p_l1243_5b54c06045_122)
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
                        value_124 = local_t2p_l1243_5b54c06045_122
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = "add"
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_125, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l1244_e0127f2446_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l1244_e0127f2446_129)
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
                        value_131 = local_t2p_l1243_5b54c06045_122
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l1244_e0127f2446_129
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_132, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l1245_da2743213b_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l1245_da2743213b_135)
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
                    value_137 = local_t2p_l1245_da2743213b_135
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = local_t2p_l1243_5b54c06045_122
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = local_t2p_l1244_e0127f2446_129
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_143 = local_t2p_l1233_02930c609c_11
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _roots.keep(_Vector([value_146], 1))
                            local_t2p_l1246_5287da8115_147 = _roots.bind(_Cell(value_147))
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
                        value_149 = _roots.keep(local_t2p_l1246_5287da8115_147)
                        value_150 = value_149
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_138, value_140, value_142, value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = value_152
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
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l1233_02930c609c_11
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                        _stmt_stack[-1].append(value_156)
                        local_t2p_l1247_0bd84eebd7_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l1247_0bd84eebd7_156)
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
                        value_158 = local_t2p_l1247_0bd84eebd7_156
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = "then"
                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_159, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l1248_b638bb0326_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l1248_b638bb0326_163)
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
                        value_165 = local_t2p_l1247_0bd84eebd7_156
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = local_t2p_l1248_b638bb0326_163
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_166, value_168)
                        _stmt_stack[-1].append(value_169)
                        local_t2p_l1249_20ebb28f4c_169 = value_169
                        _roots.scopes[-1].append(local_t2p_l1249_20ebb28f4c_169)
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
                    value_171 = local_t2p_l1249_20ebb28f4c_169
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l1247_0bd84eebd7_156
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = local_t2p_l1248_b638bb0326_163
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_177 = _Cell("")
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(0.0)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell("()=>{this.disposals.delete(disposal)}")
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(False)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(True)
                            _stmt_stack[-1].append(value_181)
                            value_182 = local_t2p_l1225_5f46dc2204_0.get()
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = local_t2p_l1226_e7e65226d2_1.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = local_t2p_l1233_02930c609c_11
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            def value_188(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_189 = capture0.get()
                                    value_190 = _Cell(value_189)
                                    value_191 = capture1.get()
                                    value_192 = _storage._copy_e18b50ad06c684(value_191, True)
                                    value_193 = _Cell(value_192)
                                    value_194 = capture2.get()
                                    value_195 = _Cell(value_194)
                                    return value_188(value_190, value_193, value_195)
                                return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_8196____2f864d81f8), (state, capture0, capture1, capture2,))
                            value_196 = _roots.keep(value_188(value_183, value_185, value_187))
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_177, value_178, value_179, value_180, value_181, value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell("")
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(1.0)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell("error=>{console.error(`client-modules: could not dispose isolated Realm ${id}`,error)}")
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(False)
                            _stmt_stack[-1].append(value_203)
                            value_204 = _Cell(True)
                            _stmt_stack[-1].append(value_204)
                            value_205 = local_t2p_l1225_5f46dc2204_0.get()
                            _stmt_stack[-1].append(value_205)
                            value_206 = _Cell(value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = local_t2p_l1227_ef2c531b43_2.get()
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            def value_209(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_call_8234____b2dc94a0bf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_210 = capture0.get()
                                    value_211 = _Cell(value_210)
                                    value_212 = capture1.get()
                                    value_213 = _storage._copy_e18b50ad06c684(value_212, True)
                                    value_214 = _Cell(value_213)
                                    return value_209(value_211, value_214)
                                return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_call_8234____b2dc94a0bf, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_call_8234____b2dc94a0bf), (state, capture0, capture1,))
                            value_215 = _roots.keep(value_209(value_206, value_208))
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_200, value_201, value_202, value_203, value_204, value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = _roots.keep(_Vector([value_199, value_218], 2))
                            local_t2p_l1250_b33f2a40c3_219 = _roots.bind(_Cell(value_219))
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
                        value_221 = _roots.keep(local_t2p_l1250_b33f2a40c3_219)
                        value_222 = value_221
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_172, value_174, value_176, value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = value_224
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
                value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_226)
                return value_226
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_8488_870_5c85c8e64e = False
def fn_boot_1_script_src_mjs_t2p_async_8488_870_5c85c8e64e(state, local_t2p_l1323_d093f98300_0, local_t2p_l1324_4e4b2a8f03_1, local_t2p_l1325_1b71715160_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8488_870_5c85c8e64e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8488_870_5c85c8e64e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8488_870_5c85c8e64e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8488_870_5c85c8e64e = True
    with state._heap.frame(state, (local_t2p_l1323_d093f98300_0, local_t2p_l1324_4e4b2a8f03_1, local_t2p_l1325_1b71715160_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1325_1b71715160_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1325_1b71715160_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_9)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_903_2d9a50b391 = False
def fn_boot_1_script_src_mjs_t2p_async_8859_903_2d9a50b391(state, local_t2p_l1418_902e7ed3e9_0, local_t2p_l1419_3bca362783_1, local_t2p_l1420_5cc24457d0_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_903_2d9a50b391"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_903_2d9a50b391, unit_757fa30fdc3a, unit_75a536f41d06, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_903_2d9a50b391:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_903_2d9a50b391 = True
    with state._heap.frame(state, (local_t2p_l1418_902e7ed3e9_0, local_t2p_l1419_3bca362783_1, local_t2p_l1420_5cc24457d0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1420_5cc24457d0_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1420_5cc24457d0_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l1418_902e7ed3e9_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1419_3bca362783_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_8859_906_9bfad03371(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_8859_906_9bfad03371, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_8859_906_9bfad03371), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_21)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1420_5cc24457d0_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1418_902e7ed3e9_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1419_3bca362783_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_8859_900_853c2e1747(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_8859_900_853c2e1747, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_8859_900_853c2e1747), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_35)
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

_linked_fn_boot_1_script_src_mjs_t2p_ctor_7067____d8ae327f2a = False
def fn_boot_1_script_src_mjs_t2p_ctor_7067____d8ae327f2a(state, local_t2p_l1506_64be332e84_0, local_t2p_l1507_9728d5a870_1, local_t2p_l1508_b6b480bde9_2, local_t2p_l1509_b53483743d_3, local_t2p_l1510_6138a3bfe8_4, local_t2p_l1511_ccf4a2c3c8_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_ctor_7067____d8ae327f2a"
    global _linked_fn_boot_1_script_src_mjs_t2p_ctor_7067____d8ae327f2a, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_ctor_7067____d8ae327f2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_ctor_7067____d8ae327f2a = True
    with state._heap.frame(state, (local_t2p_l1506_64be332e84_0, local_t2p_l1507_9728d5a870_1, local_t2p_l1508_b6b480bde9_2, local_t2p_l1509_b53483743d_3, local_t2p_l1510_6138a3bfe8_4, local_t2p_l1511_ccf4a2c3c8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("main")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_8, value_9, value_11)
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
                value_13 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("bindings")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_14, value_15, value_17)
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
                value_19 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("places")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("Map")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = _Vector([], 0)
                        local_t2p_l1512_9bdb08a4b7_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l1512_9bdb08a4b7_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_20, value_21, value_32)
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
                value_34 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("disposals")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("Set")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    try:
                        value_41 = _Vector([], 0)
                        local_t2p_l1513_dfad8940a9_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l1513_dfad8940a9_41)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_40, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_35, value_36, value_47)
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
                value_49 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("registry")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_50, value_51, value_53)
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
                value_55 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("closed")
                _stmt_stack[-1].append(value_57)
                value_58 = False
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_56, value_57, value_60)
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
                value_62 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("installRealmRegistry")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(1.0)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("registry=>{this.registry=registry;return()=>{if(this.registry===registry)this.registry=void 0}}")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l1506_64be332e84_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l1508_b6b480bde9_2.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                        value_79 = _Cell(value_78)
                        return value_74(value_76, value_79)
                    return _Function(fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_call_7228____ed6926969d), (state, capture0, capture1,))
                value_80 = _roots.keep(value_74(value_71, value_73))
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_65, value_66, value_67, value_68, value_69, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_63, value_64, value_83)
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
                    try:
                        value_85 = local_t2p_l1508_b6b480bde9_2.get()
                        local_t2p_l1514_fb6db232c5_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l1514_fb6db232c5_85)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_87 = "main"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        local_t2p_l1515_03dadc0f6a_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l1515_03dadc0f6a_88)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_90 = local_t2p_l1509_b53483743d_3.get()
                            local_t2p_l1516_06f61a9aa2_90 = value_90
                            _roots.scopes[-1].append(local_t2p_l1516_06f61a9aa2_90)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l1514_fb6db232c5_85
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l1515_03dadc0f6a_88
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l1516_06f61a9aa2_90
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(True)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_93, value_95, value_97, value_98)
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
                        value_100 = local_t2p_l1516_06f61a9aa2_90
                        value_101 = value_100
                    value_102 = _roots.keep(value_101)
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
                    try:
                        value_103 = local_t2p_l1508_b6b480bde9_2.get()
                        local_t2p_l1517_e1e7112b94_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l1517_e1e7112b94_103)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_105 = "bindings"
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                        local_t2p_l1518_a18278d261_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l1518_a18278d261_106)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_108 = local_t2p_l1510_6138a3bfe8_4.get()
                            local_t2p_l1519_3a6d5b8c39_108 = value_108
                            _roots.scopes[-1].append(local_t2p_l1519_3a6d5b8c39_108)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_110 = local_t2p_l1517_e1e7112b94_103
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l1518_a18278d261_106
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l1519_3a6d5b8c39_108
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(True)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_111, value_113, value_115, value_116)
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
                        value_118 = local_t2p_l1519_3a6d5b8c39_108
                        value_119 = value_118
                    value_120 = _roots.keep(value_119)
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
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_121)
                return value_121
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_method_9823____825d002b2b = False
def fn_boot_1_script_src_mjs_t2p_method_9823____825d002b2b(state, local_t2p_l1574_538c9becae_0, local_t2p_l1575_20a0f2bf0e_1, local_t2p_l1576_0335a5efcf_2, local_t2p_l1577_59efa7a20f_3, local_t2p_l1578_7ac6d9586f_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_9823____825d002b2b"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_9823____825d002b2b, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_9823____825d002b2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_method_9823____825d002b2b = True
    with state._heap.frame(state, (local_t2p_l1574_538c9becae_0, local_t2p_l1575_20a0f2bf0e_1, local_t2p_l1576_0335a5efcf_2, local_t2p_l1577_59efa7a20f_3, local_t2p_l1578_7ac6d9586f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1576_0335a5efcf_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1578_7ac6d9586f_4.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("host")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1578_7ac6d9586f_4.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("page")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _roots.keep(_Vector([value_16, value_21], 2))
                        local_t2p_l1579_8206e46504_22 = _roots.bind(_Cell(value_22))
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
                    value_24 = _roots.keep(local_t2p_l1579_8206e46504_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("sameRelease")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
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
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_30)
                return value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_10481____3e95823892 = False
def fn_boot_1_script_src_mjs_t2p_call_10481____3e95823892(state, local_t2p_l1651_c6cff4643a_0, local_t2p_l1652_9702237bc9_1, local_t2p_l1653_8a65f493a7_2, local_t2p_l1654_2f434f69d8_3, local_t2p_l1655_2e621b3027_4, local_t2p_l1656_22616d5f26_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_10481____3e95823892"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_10481____3e95823892, unit_75a536f41d06, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_10481____3e95823892:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_10481____3e95823892 = True
    with state._heap.frame(state, (local_t2p_l1651_c6cff4643a_0, local_t2p_l1652_9702237bc9_1, local_t2p_l1653_8a65f493a7_2, local_t2p_l1654_2f434f69d8_3, local_t2p_l1655_2e621b3027_4, local_t2p_l1656_22616d5f26_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1651_c6cff4643a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1652_9702237bc9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1653_8a65f493a7_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1654_2f434f69d8_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1655_2e621b3027_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1656_22616d5f26_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_method_10481___cacd2924fd(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_boot_1_script_src_mjs_t2p_ctor_9588____d7b97a7adb = False
def fn_boot_1_script_src_mjs_t2p_ctor_9588____d7b97a7adb(state, local_t2p_l1657_176301b59b_0, local_t2p_l1658_8720df9d88_1, local_t2p_l1659_bbf23fe095_2, local_t2p_l1660_fd26f1426b_3, local_t2p_l1661_52dbb4c987_4, local_t2p_l1662_2eeae88397_5, local_t2p_l1663_6fcafa651f_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_ctor_9588____d7b97a7adb"
    global _linked_fn_boot_1_script_src_mjs_t2p_ctor_9588____d7b97a7adb, unit_2f7e39581062, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_ctor_9588____d7b97a7adb:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_ctor_9588____d7b97a7adb = True
    with state._heap.frame(state, (local_t2p_l1657_176301b59b_0, local_t2p_l1658_8720df9d88_1, local_t2p_l1659_bbf23fe095_2, local_t2p_l1660_fd26f1426b_3, local_t2p_l1661_52dbb4c987_4, local_t2p_l1662_2eeae88397_5, local_t2p_l1663_6fcafa651f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1661_52dbb4c987_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("page")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_9, value_10, value_12)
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
                value_14 = local_t2p_l1661_52dbb4c987_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("change")
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1664_c9faccc141_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1664_c9faccc141_17)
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
                        value_19 = local_t2p_l1664_c9faccc141_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("getSnapshot")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("getSnapshot")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(0.0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("()=>this.snapshot")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1657_176301b59b_0.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l1661_52dbb4c987_4.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        def value_31(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_9619____a7d72d2198(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_32 = capture0.get()
                                value_33 = _Cell(value_32)
                                value_34 = capture1.get()
                                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                                value_36 = _Cell(value_35)
                                return value_31(value_33, value_36)
                            return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_9619____a7d72d2198, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_9619____a7d72d2198), (state, capture0, capture1,))
                        value_37 = _roots.keep(value_31(value_28, value_30))
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_22, value_23, value_24, value_25, value_26, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_20, value_21, value_40)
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
                        value_42 = local_t2p_l1664_c9faccc141_17
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(1.0)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("listener=>{this.listeners.add(listener);return()=>{this.listeners.delete(listener)}}")
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(False)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(True)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l1657_176301b59b_0.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l1661_52dbb4c987_4.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        def value_54(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_55 = capture0.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture1.get()
                                value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                                value_59 = _Cell(value_58)
                                return value_54(value_56, value_59)
                            return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_9647____0ff2a89c69), (state, capture0, capture1,))
                        value_60 = _roots.keep(value_54(value_51, value_53))
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_45, value_46, value_47, value_48, value_49, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_43, value_44, value_63)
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
                    value_65 = local_t2p_l1664_c9faccc141_17
                    value_66 = value_65
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_15, value_16, value_67)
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
                value_69 = local_t2p_l1661_52dbb4c987_4.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("snapshot")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_70, value_71, value_73)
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
                value_75 = local_t2p_l1661_52dbb4c987_4.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("listeners")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("Set")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(True)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                with _roots.heap.scope_context:
                    try:
                        value_82 = _Vector([], 0)
                        local_t2p_l1665_b144d6a97b_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l1665_b144d6a97b_82)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_81, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_76, value_77, value_88)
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
                value_90 = local_t2p_l1661_52dbb4c987_4.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("host")
                _stmt_stack[-1].append(value_92)
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_91, value_92, value_94)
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
                value_96 = local_t2p_l1661_52dbb4c987_4.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("dismissed")
                _stmt_stack[-1].append(value_98)
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_97, value_98, value_100)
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
                    try:
                        value_102 = local_t2p_l1661_52dbb4c987_4.get()
                        local_t2p_l1666_30135c028e_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l1666_30135c028e_102)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_104 = "page"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        local_t2p_l1667_c06ade3d60_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l1667_c06ade3d60_105)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_107 = local_t2p_l1662_2eeae88397_5.get()
                            local_t2p_l1668_37c393edcf_107 = value_107
                            _roots.scopes[-1].append(local_t2p_l1668_37c393edcf_107)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l1666_30135c028e_102
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l1667_c06ade3d60_105
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = local_t2p_l1668_37c393edcf_107
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(True)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_110, value_112, value_114, value_115)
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
                        value_117 = local_t2p_l1668_37c393edcf_107
                        value_118 = value_117
                    value_119 = _roots.keep(value_118)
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
                    try:
                        value_120 = local_t2p_l1661_52dbb4c987_4.get()
                        local_t2p_l1669_9d7e7266e5_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l1669_9d7e7266e5_120)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_122 = "host"
                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                        local_t2p_l1670_d1f716a6cc_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l1670_d1f716a6cc_123)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_125 = local_t2p_l1662_2eeae88397_5.get()
                            local_t2p_l1671_6371ac42f6_125 = value_125
                            _roots.scopes[-1].append(local_t2p_l1671_6371ac42f6_125)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_127 = local_t2p_l1669_9d7e7266e5_120
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = local_t2p_l1670_d1f716a6cc_123
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l1671_6371ac42f6_125
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(True)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_128, value_130, value_132, value_133)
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
                        value_135 = local_t2p_l1671_6371ac42f6_125
                        value_136 = value_135
                    value_137 = _roots.keep(value_136)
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
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_138)
                return value_138
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_11140____c3cfc86f58 = False
def fn_boot_1_script_src_mjs_t2p_call_11140____c3cfc86f58(state, local_t2p_l1718_b778939fb9_0, local_t2p_l1719_f3dbdfe22f_1, local_t2p_l1720_a205effc23_2, local_t2p_l1721_2091e83c55_3, local_t2p_l1722_6f7e1af8a8_4, local_t2p_l1723_8c3b309948_5, local_t2p_l1724_6f8d172757_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_11140____c3cfc86f58"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_11140____c3cfc86f58, unit_75a536f41d06
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_11140____c3cfc86f58:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        _linked_fn_boot_1_script_src_mjs_t2p_call_11140____c3cfc86f58 = True
    with state._heap.frame(state, (local_t2p_l1718_b778939fb9_0, local_t2p_l1719_f3dbdfe22f_1, local_t2p_l1720_a205effc23_2, local_t2p_l1721_2091e83c55_3, local_t2p_l1722_6f7e1af8a8_4, local_t2p_l1723_8c3b309948_5, local_t2p_l1724_6f8d172757_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1718_b778939fb9_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1719_f3dbdfe22f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1720_a205effc23_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1724_6f8d172757_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1721_2091e83c55_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1722_6f7e1af8a8_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_fn_11140____12cd763098(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_boot_1_script_src_mjs_t2p_call_10969____689f03413f = False
def fn_boot_1_script_src_mjs_t2p_call_10969____689f03413f(state, local_t2p_l1762_7b5c061821_0, local_t2p_l1763_196a0fa073_1, local_t2p_l1764_761977bbe0_2, local_t2p_l1765_66a86edfd2_3, local_t2p_l1766_b803a03842_4, local_t2p_l1767_da81caf929_5, local_t2p_l1768_42c9df9c34_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_10969____689f03413f"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_10969____689f03413f, unit_75a536f41d06
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_10969____689f03413f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        _linked_fn_boot_1_script_src_mjs_t2p_call_10969____689f03413f = True
    with state._heap.frame(state, (local_t2p_l1762_7b5c061821_0, local_t2p_l1763_196a0fa073_1, local_t2p_l1764_761977bbe0_2, local_t2p_l1765_66a86edfd2_3, local_t2p_l1766_b803a03842_4, local_t2p_l1767_da81caf929_5, local_t2p_l1768_42c9df9c34_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1762_7b5c061821_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1763_196a0fa073_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1764_761977bbe0_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1768_42c9df9c34_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1765_66a86edfd2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1766_b803a03842_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_fn_10969____988d0fe77c(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_6f9313e659 = False
def fn_boot_1_script_src_mjs_t2p_async_15260_15_6f9313e659(state, local_t2p_l2534_59802df045_0, local_t2p_l2535_f6d4c1648e_1, local_t2p_l2536_8bc1e3e160_2, local_t2p_l2537_b88b4154ab_3, local_t2p_l2538_280bc3d4f9_4, local_t2p_l2539_daa7cef0fa_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15260_15_6f9313e659"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_6f9313e659, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_6f9313e659:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_6f9313e659 = True
    with state._heap.frame(state, (local_t2p_l2534_59802df045_0, local_t2p_l2535_f6d4c1648e_1, local_t2p_l2536_8bc1e3e160_2, local_t2p_l2537_b88b4154ab_3, local_t2p_l2538_280bc3d4f9_4, local_t2p_l2539_daa7cef0fa_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2539_daa7cef0fa_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("create_15276")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2539_daa7cef0fa_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_8, value_9, value_13)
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
                value_15 = local_t2p_l2539_daa7cef0fa_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2534_59802df045_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2535_f6d4c1648e_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2536_8bc1e3e160_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2537_b88b4154ab_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2538_280bc3d4f9_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_15260_15_3d4840a21d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture2.get()
                        value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture4.get()
                        value_40 = _Cell(value_39)
                        return value_27(value_30, value_32, value_35, value_38, value_40)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_15260_15_3d4840a21d, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_15260_15_3d4840a21d), (state, capture0, capture1, capture2, capture3, capture4,))
                value_41 = _roots.keep(value_27(value_18, value_20, value_22, value_24, value_26))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_42)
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

_linked_fn_boot_1_script_src_mjs_t2p_method_16100___3439b14bc4 = False
def fn_boot_1_script_src_mjs_t2p_method_16100___3439b14bc4(state, local_t2p_l2769_022f3063b1_0, local_t2p_l2770_a2500dc49a_1, local_t2p_l2771_750fd8f00f_2, local_t2p_l2772_2f3dbbb2c9_3, local_t2p_l2773_6a20345c5f_4, local_t2p_l2774_9c6f0d3278_5, local_t2p_l2775_f58ca8aef3_6, local_t2p_l2776_5b73c7619d_7, local_t2p_l2777_fe9804094c_8, local_t2p_l2778_f72c3ae2ed_9, local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_11):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_16100___3439b14bc4"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_16100___3439b14bc4, unit_4d89f1d7a209, unit_72981a21d3ff, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_16100___3439b14bc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_method_16100___3439b14bc4 = True
    with state._heap.frame(state, (local_t2p_l2769_022f3063b1_0, local_t2p_l2770_a2500dc49a_1, local_t2p_l2771_750fd8f00f_2, local_t2p_l2772_2f3dbbb2c9_3, local_t2p_l2773_6a20345c5f_4, local_t2p_l2774_9c6f0d3278_5, local_t2p_l2775_f58ca8aef3_6, local_t2p_l2776_5b73c7619d_7, local_t2p_l2777_fe9804094c_8, local_t2p_l2778_f72c3ae2ed_9, local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("generation")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2781_9e59dacc4d_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2781_9e59dacc4d_15)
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
                value_17 = local_t2p_l2781_9e59dacc4d_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l2780_f94fce7664_11.get()
                        local_t2p_l2782_f8b153b9a7_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2782_f8b153b9a7_19)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_21 = "generation"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        local_t2p_l2783_ca3cacd1eb_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2783_ca3cacd1eb_22)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l2782_f8b153b9a7_19
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l2783_ca3cacd1eb_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l2784_ded9404392_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l2784_ded9404392_30)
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
                        value_32 = local_t2p_l2784_ded9404392_30
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(1.0)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l2785_fac439e9ff_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l2785_fac439e9ff_35)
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
                        value_37 = local_t2p_l2782_f8b153b9a7_19
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l2783_ca3cacd1eb_22
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l2785_fac439e9ff_35
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_38, value_40, value_42, value_43)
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
                    value_45 = local_t2p_l2785_fac439e9ff_35
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_47)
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
                    try:
                        value_49 = local_t2p_l2780_f94fce7664_11.get()
                        local_t2p_l2786_55dffeaa26_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l2786_55dffeaa26_49)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l2786_55dffeaa26_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "enqueue"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l2787_f079a6e465_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l2787_f079a6e465_56)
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
                        value_58 = local_t2p_l2786_55dffeaa26_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l2787_f079a6e465_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l2788_78c6117885_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l2788_78c6117885_62)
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
                    value_64 = local_t2p_l2788_78c6117885_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2786_55dffeaa26_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l2787_f079a6e465_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_70 = _Cell("")
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(0.0)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell("()=>this.reconcile(generation)")
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(False)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(True)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l2769_022f3063b1_0.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l2780_f94fce7664_11.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l2781_9e59dacc4d_15
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            def value_81(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_16163____9acb872ce9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_82 = capture0.get()
                                    value_83 = _Cell(value_82)
                                    value_84 = capture1.get()
                                    value_85 = _storage._copy_e18b50ad06c684(value_84, True)
                                    value_86 = _Cell(value_85)
                                    value_87 = capture2.get()
                                    value_88 = _Cell(value_87)
                                    return value_81(value_83, value_86, value_88)
                                return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_16163____9acb872ce9, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_16163____9acb872ce9), (state, capture0, capture1, capture2,))
                            value_89 = _roots.keep(value_81(value_76, value_78, value_80))
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_70, value_71, value_72, value_73, value_74, value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _roots.keep(_Vector([value_92], 1))
                            local_t2p_l2789_79f1c14a75_93 = _roots.bind(_Cell(value_93))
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
                        value_95 = _roots.keep(local_t2p_l2789_79f1c14a75_93)
                        value_96 = value_95
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98
                _roots.operands[0].append(value_99)
                return value_99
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
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_100)
                return value_100
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_16323____65816b4351 = False
def fn_boot_1_script_src_mjs_t2p_call_16323____65816b4351(state, local_t2p_l2811_8f06773cca_0, local_t2p_l2812_10c0989933_1, local_t2p_l2813_0e06b263a7_2, local_t2p_l2814_3423e72b97_3, local_t2p_l2815_762c15c3b1_4, local_t2p_l2816_2b9d7cce37_5, local_t2p_l2817_95189fc10e_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_16323____65816b4351"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_16323____65816b4351, unit_4546ae49b926, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_16323____65816b4351:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_16323____65816b4351 = True
    with state._heap.frame(state, (local_t2p_l2811_8f06773cca_0, local_t2p_l2812_10c0989933_1, local_t2p_l2813_0e06b263a7_2, local_t2p_l2814_3423e72b97_3, local_t2p_l2815_762c15c3b1_4, local_t2p_l2816_2b9d7cce37_5, local_t2p_l2817_95189fc10e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2811_8f06773cca_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2812_10c0989933_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2813_0e06b263a7_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2817_95189fc10e_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2814_3423e72b97_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2815_762c15c3b1_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2817_95189fc10e_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_fn_16323____be97a5eb40(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_02ab7773f2 = False
def fn_boot_1_script_src_mjs_t2p_async_16379_16_02ab7773f2(state, local_t2p_l2823_0fa3890b04_0, local_t2p_l2824_d54d396d1b_1, local_t2p_l2825_7f01bf7a72_2, local_t2p_l2826_4d5ee6d41e_3, local_t2p_l2827_437ffdb266_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16379_16_02ab7773f2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_02ab7773f2, unit_3d0c4d3b503e, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_02ab7773f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_02ab7773f2 = True
    with state._heap.frame(state, (local_t2p_l2823_0fa3890b04_0, local_t2p_l2824_d54d396d1b_1, local_t2p_l2825_7f01bf7a72_2, local_t2p_l2826_4d5ee6d41e_3, local_t2p_l2827_437ffdb266_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2827_437ffdb266_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l2828_43e9d7cc39_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l2828_43e9d7cc39_8)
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
                        value_10 = local_t2p_l2828_43e9d7cc39_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "publish"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l2829_46c3f3d9ea_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l2829_46c3f3d9ea_15)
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
                        value_17 = local_t2p_l2828_43e9d7cc39_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2829_46c3f3d9ea_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l2830_06e9b8a91d_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l2830_06e9b8a91d_21)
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
                    value_23 = local_t2p_l2830_06e9b8a91d_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2828_43e9d7cc39_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2829_46c3f3d9ea_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2831_ff698e289d_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2831_ff698e289d_29)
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
                                    value_31 = local_t2p_l2831_ff698e289d_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("syncing")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = False
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_32, value_33, value_36)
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
                                    value_38 = local_t2p_l2831_ff698e289d_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell("failures")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l2827_437ffdb266_4.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("snapshot")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("failures")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_39, value_40, value_50)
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
                                value_52 = local_t2p_l2831_ff698e289d_29
                                value_53 = value_52
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _roots.keep(_Vector([value_54], 1))
                            local_t2p_l2832_bc805943a5_55 = _roots.bind(_Cell(value_55))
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
                        value_57 = _roots.keep(local_t2p_l2832_bc805943a5_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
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
                value_62 = local_t2p_l2827_437ffdb266_4.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2823_0fa3890b04_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l2824_d54d396d1b_1.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l2825_7f01bf7a72_2.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l2826_4d5ee6d41e_3.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_16379_16_4ecf6f34f2(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _storage._copy_e18b50ad06c684(value_73, True)
                        value_75 = _Cell(value_74)
                        value_76 = capture1.get()
                        value_77 = _storage._copy_e18b50ad06c684(value_76, True)
                        value_78 = _Cell(value_77)
                        value_79 = capture2.get()
                        value_80 = _storage._copy_e18b50ad06c684(value_79, True)
                        value_81 = _Cell(value_80)
                        value_82 = capture3.get()
                        value_83 = _Cell(value_82)
                        return value_72(value_75, value_78, value_81, value_83)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_16379_16_4ecf6f34f2, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_16379_16_4ecf6f34f2), (state, capture0, capture1, capture2, capture3,))
                value_84 = _roots.keep(value_72(value_65, value_67, value_69, value_71))
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_63, value_85)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_d0eaea513f = False
def fn_boot_1_script_src_mjs_t2p_async_16379_16_d0eaea513f(state, local_t2p_l2982_bd5ce9c8b0_0, local_t2p_l2983_3faeab1e86_1, local_t2p_l2984_cbe4bb373e_2, local_t2p_l2985_684f23c99a_3, local_t2p_l2986_928f54bfa2_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16379_16_d0eaea513f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_d0eaea513f, unit_2a1fc5025fbf, unit_4d89f1d7a209, unit_72981a21d3ff, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_d0eaea513f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_d0eaea513f = True
    with state._heap.frame(state, (local_t2p_l2982_bd5ce9c8b0_0, local_t2p_l2983_3faeab1e86_1, local_t2p_l2984_cbe4bb373e_2, local_t2p_l2985_684f23c99a_3, local_t2p_l2986_928f54bfa2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2986_928f54bfa2_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2986_928f54bfa2_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("desired")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("modules")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2987_500d4e8520_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2987_500d4e8520_16)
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
                        value_18 = local_t2p_l2987_500d4e8520_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "find"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2988_e06f566516_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2988_e06f566516_23)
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
                        value_25 = local_t2p_l2987_500d4e8520_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l2988_e06f566516_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l2989_ac45644fe9_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l2989_ac45644fe9_29)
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
                    value_31 = local_t2p_l2989_ac45644fe9_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l2987_500d4e8520_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l2988_e06f566516_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = _Cell("")
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(1.0)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("row=>row.id===id")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(False)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(True)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l2985_684f23c99a_3.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l2983_3faeab1e86_1.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            def value_46(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_16429____4a6bd95a24(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_47 = capture0.get()
                                    value_48 = _Cell(value_47)
                                    value_49 = capture1.get()
                                    value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                                    value_51 = _Cell(value_50)
                                    return value_46(value_48, value_51)
                                return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_16429____4a6bd95a24, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_16429____4a6bd95a24), (state, capture0, capture1,))
                            value_52 = _roots.keep(value_46(value_43, value_45))
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_37, value_38, value_39, value_40, value_41, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_55], 1))
                            local_t2p_l2990_f665050296_56 = _roots.bind(_Cell(value_56))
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
                        value_58 = _roots.keep(local_t2p_l2990_f665050296_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_63)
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
                value_65 = local_t2p_l2986_928f54bfa2_4.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l2982_bd5ce9c8b0_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l2983_3faeab1e86_1.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l2984_cbe4bb373e_2.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l2985_684f23c99a_3.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                def value_75(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16379_16_1f97cffab6(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _storage._copy_e18b50ad06c684(value_76, True)
                        value_78 = _Cell(value_77)
                        value_79 = capture1.get()
                        value_80 = _storage._copy_e18b50ad06c684(value_79, True)
                        value_81 = _Cell(value_80)
                        value_82 = capture2.get()
                        value_83 = _storage._copy_e18b50ad06c684(value_82, True)
                        value_84 = _Cell(value_83)
                        value_85 = capture3.get()
                        value_86 = _Cell(value_85)
                        return value_75(value_78, value_81, value_84, value_86)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16379_16_1f97cffab6, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16379_16_1f97cffab6), (state, capture0, capture1, capture2, capture3,))
                value_87 = _roots.keep(value_75(value_68, value_70, value_72, value_74))
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_66, value_88)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_17003____89d39c30f7 = False
def fn_boot_1_script_src_mjs_t2p_call_17003____89d39c30f7(state, local_t2p_l3148_6f6045b7e7_0, local_t2p_l3149_b822c2e052_1, local_t2p_l3150_e6c8b2b259_2, local_t2p_l3151_dfbaa1d4ad_3, local_t2p_l3152_f7d00e373d_4, local_t2p_l3153_374439c096_5, local_t2p_l3154_7cdae9ef5a_6, local_t2p_l3155_6f830824e2_7, local_t2p_l3156_e573643a58_8, local_t2p_l3157_c341b06b76_9, local_t2p_l3158_8691571d4f_10, local_t2p_l3159_1899719eaf_11, local_t2p_l3160_2ef7bd4e38_12):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_17003____89d39c30f7"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_17003____89d39c30f7, unit_a1c2deaa9dde, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_17003____89d39c30f7:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_17003____89d39c30f7 = True
    with state._heap.frame(state, (local_t2p_l3148_6f6045b7e7_0, local_t2p_l3149_b822c2e052_1, local_t2p_l3150_e6c8b2b259_2, local_t2p_l3151_dfbaa1d4ad_3, local_t2p_l3152_f7d00e373d_4, local_t2p_l3153_374439c096_5, local_t2p_l3154_7cdae9ef5a_6, local_t2p_l3155_6f830824e2_7, local_t2p_l3156_e573643a58_8, local_t2p_l3157_c341b06b76_9, local_t2p_l3158_8691571d4f_10, local_t2p_l3159_1899719eaf_11, local_t2p_l3160_2ef7bd4e38_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3148_6f6045b7e7_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3149_b822c2e052_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3150_e6c8b2b259_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3151_dfbaa1d4ad_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3152_f7d00e373d_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3153_374439c096_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3154_7cdae9ef5a_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3155_6f830824e2_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3156_e573643a58_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3157_c341b06b76_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3158_8691571d4f_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3159_1899719eaf_11.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3160_2ef7bd4e38_12.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_method_17003___4579bf0fc8(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_42)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def = False
def fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def(state, local_t2p_l3633_9c43504fba_0, local_t2p_l3634_6ed8cbc9bd_1, local_t2p_l3635_7c7cc2293b_2, local_t2p_l3636_373a0adb2b_3, local_t2p_l3637_d3a20ddc66_4, local_t2p_l3638_05e46f4345_5, local_t2p_l3639_baeb7dc082_6, local_t2p_l3640_513d6ca7bb_7, local_t2p_l3641_2218f13ef3_8, local_t2p_l3642_382eb4bc2c_9, local_t2p_l3643_507f0858b8_10, local_t2p_l3644_6c97c1463e_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def = True
    with state._heap.frame(state, (local_t2p_l3633_9c43504fba_0, local_t2p_l3634_6ed8cbc9bd_1, local_t2p_l3635_7c7cc2293b_2, local_t2p_l3636_373a0adb2b_3, local_t2p_l3637_d3a20ddc66_4, local_t2p_l3638_05e46f4345_5, local_t2p_l3639_baeb7dc082_6, local_t2p_l3640_513d6ca7bb_7, local_t2p_l3641_2218f13ef3_8, local_t2p_l3642_382eb4bc2c_9, local_t2p_l3643_507f0858b8_10, local_t2p_l3644_6c97c1463e_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3644_6c97c1463e_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3644_6c97c1463e_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3633_9c43504fba_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3634_6ed8cbc9bd_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3635_7c7cc2293b_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3636_373a0adb2b_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3637_d3a20ddc66_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3638_05e46f4345_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3639_baeb7dc082_6.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3640_513d6ca7bb_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3641_2218f13ef3_8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3642_382eb4bc2c_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3643_507f0858b8_10.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17828_18_26d8dae433(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture9.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture10.get()
                        value_63 = _Cell(value_62)
                        return value_41(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17828_18_26d8dae433, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17828_18_26d8dae433), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_64 = _roots.keep(value_41(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_14, value_18, value_65)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_a8fffac2f7 = False
def fn_boot_1_script_src_mjs_t2p_async_17828_18_a8fffac2f7(state, local_t2p_l3645_6f77e07672_0, local_t2p_l3646_44624b2281_1, local_t2p_l3647_1bed75e947_2, local_t2p_l3648_a174e131e7_3, local_t2p_l3649_ec9a710ef4_4, local_t2p_l3650_c51fcd0a87_5, local_t2p_l3651_f4f1aec9b2_6, local_t2p_l3652_5680101a34_7, local_t2p_l3653_2b8f7e346e_8, local_t2p_l3654_2f1269a62e_9, local_t2p_l3655_68ca2845a2_10, local_t2p_l3656_2b9d6fabb8_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_18_a8fffac2f7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_a8fffac2f7, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_a8fffac2f7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_a8fffac2f7 = True
    with state._heap.frame(state, (local_t2p_l3645_6f77e07672_0, local_t2p_l3646_44624b2281_1, local_t2p_l3647_1bed75e947_2, local_t2p_l3648_a174e131e7_3, local_t2p_l3649_ec9a710ef4_4, local_t2p_l3650_c51fcd0a87_5, local_t2p_l3651_f4f1aec9b2_6, local_t2p_l3652_5680101a34_7, local_t2p_l3653_2b8f7e346e_8, local_t2p_l3654_2f1269a62e_9, local_t2p_l3655_68ca2845a2_10, local_t2p_l3656_2b9d6fabb8_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3656_2b9d6fabb8_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l3656_2b9d6fabb8_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("entry_17836")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("fiber")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l3657_ea21d5970f_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l3657_ea21d5970f_21)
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
                    value_23 = local_t2p_l3657_ea21d5970f_21
                    value_24 = value_23.tag
                    value_25 = value_24 == 0
                    value_26 = value_25
                    if not value_25:
                        value_27 = local_t2p_l3657_ea21d5970f_21
                        value_28 = value_27.tag
                        value_29 = value_28 == 1
                        value_26 = value_29
                    if value_26:
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_31)
                        value_30 = value_31
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_32 = local_t2p_l3657_ea21d5970f_21
                                local_t2p_l3658_b1abc3f158_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l3658_b1abc3f158_32)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l3658_b1abc3f158_32
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = "await"
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l3659_0fe7a21bfe_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l3659_0fe7a21bfe_39)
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
                                value_41 = local_t2p_l3658_b1abc3f158_32
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l3659_0fe7a21bfe_39
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l3660_1d5d4ce995_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l3660_1d5d4ce995_45)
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
                            value_47 = local_t2p_l3660_1d5d4ce995_45
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l3658_b1abc3f158_32
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l3659_0fe7a21bfe_39
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            with _roots.heap.scope_context:
                                try:
                                    value_53 = _Vector([], 0)
                                    local_t2p_l3661_4dc90b18b4_53 = _roots.bind(_Cell(value_53))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_55 = _roots.keep(local_t2p_l3661_4dc90b18b4_53)
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = value_58
                        value_30 = value_59
                    value_60 = _roots.keep(value_30)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_61)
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
                value_63 = local_t2p_l3656_2b9d6fabb8_11.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l3645_6f77e07672_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l3646_44624b2281_1.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3647_1bed75e947_2.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l3648_a174e131e7_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l3649_ec9a710ef4_4.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l3650_c51fcd0a87_5.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l3651_f4f1aec9b2_6.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l3652_5680101a34_7.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l3653_2b8f7e346e_8.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l3654_2f1269a62e_9.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l3655_68ca2845a2_10.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_88 = capture0.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture1.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture2.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture3.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture4.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture5.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture6.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture7.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture8.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture9.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture10.get()
                        value_109 = _Cell(value_108)
                        return value_87(value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_17828_18_3d9c9d1def), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_110 = _roots.keep(value_87(value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86))
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_64, value_111)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_408d899fcd = False
def fn_boot_1_script_src_mjs_t2p_async_17828_18_408d899fcd(state, local_t2p_l3714_5ff7054921_0, local_t2p_l3715_5d6e6b5bcc_1, local_t2p_l3716_368c3678c3_2, local_t2p_l3717_99ae79391c_3, local_t2p_l3718_ae1a8eee94_4, local_t2p_l3719_cfd931711f_5, local_t2p_l3720_1b1450e5c8_6, local_t2p_l3721_142ef24494_7, local_t2p_l3722_5c14e8ee6e_8, local_t2p_l3723_a1300b7e6f_9, local_t2p_l3724_aeb2fec6c3_10, local_t2p_l3725_272d9ce349_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_18_408d899fcd"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_408d899fcd, unit_72981a21d3ff, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_408d899fcd:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_408d899fcd = True
    with state._heap.frame(state, (local_t2p_l3714_5ff7054921_0, local_t2p_l3715_5d6e6b5bcc_1, local_t2p_l3716_368c3678c3_2, local_t2p_l3717_99ae79391c_3, local_t2p_l3718_ae1a8eee94_4, local_t2p_l3719_cfd931711f_5, local_t2p_l3720_1b1450e5c8_6, local_t2p_l3721_142ef24494_7, local_t2p_l3722_5c14e8ee6e_8, local_t2p_l3723_a1300b7e6f_9, local_t2p_l3724_aeb2fec6c3_10, local_t2p_l3725_272d9ce349_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3725_272d9ce349_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l3725_272d9ce349_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l3726_9d3c5b6680_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l3726_9d3c5b6680_17)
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
                        value_19 = local_t2p_l3726_9d3c5b6680_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "current"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l3727_18fc6cadb8_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l3727_18fc6cadb8_24)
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
                        value_26 = local_t2p_l3726_9d3c5b6680_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l3727_18fc6cadb8_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l3728_b228c706fa_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l3728_b228c706fa_30)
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
                    value_32 = local_t2p_l3728_b228c706fa_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l3726_9d3c5b6680_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l3727_18fc6cadb8_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l3725_272d9ce349_11.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("generation_17849")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_42], 1))
                            local_t2p_l3729_b204ce5382_43 = _roots.bind(_Cell(value_43))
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
                        value_45 = _roots.keep(local_t2p_l3729_b204ce5382_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                value_52 = not (value_51)
                value_53 = value_52
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_55)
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
                value_57 = local_t2p_l3725_272d9ce349_11.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l3714_5ff7054921_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l3715_5d6e6b5bcc_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l3716_368c3678c3_2.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l3717_99ae79391c_3.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l3718_ae1a8eee94_4.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3719_cfd931711f_5.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l3720_1b1450e5c8_6.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l3721_142ef24494_7.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l3722_5c14e8ee6e_8.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l3723_a1300b7e6f_9.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l3724_aeb2fec6c3_10.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_17828_18_d8a23ead3b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture1.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture2.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture3.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture4.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture5.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture6.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture7.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture8.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture9.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture10.get()
                        value_103 = _Cell(value_102)
                        return value_81(value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_17828_18_d8a23ead3b, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_17828_18_d8a23ead3b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_104 = _roots.keep(value_81(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_58, value_105)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67 = False
def fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67(state, local_t2p_l3799_11c504223d_0, local_t2p_l3800_3cfd08c112_1, local_t2p_l3801_67aa01617e_2, local_t2p_l3802_9a035e759e_3, local_t2p_l3803_409e33991c_4, local_t2p_l3804_9fb21ab27d_5, local_t2p_l3805_5e3206696f_6, local_t2p_l3806_15eaeeb1c6_7, local_t2p_l3807_27974be12e_8, local_t2p_l3808_832fb6602a_9, local_t2p_l3809_177c7c6a7e_10, local_t2p_l3810_4555cb7382_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_f0173dac67 = True
    with state._heap.frame(state, (local_t2p_l3799_11c504223d_0, local_t2p_l3800_3cfd08c112_1, local_t2p_l3801_67aa01617e_2, local_t2p_l3802_9a035e759e_3, local_t2p_l3803_409e33991c_4, local_t2p_l3804_9fb21ab27d_5, local_t2p_l3805_5e3206696f_6, local_t2p_l3806_15eaeeb1c6_7, local_t2p_l3807_27974be12e_8, local_t2p_l3808_832fb6602a_9, local_t2p_l3809_177c7c6a7e_10, local_t2p_l3810_4555cb7382_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l3810_4555cb7382_11.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("index")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3811_3d0f0b9db5_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3811_3d0f0b9db5_18)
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
                        value_20 = local_t2p_l3811_3d0f0b9db5_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "releaseReplaced"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l3812_909b6b106b_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l3812_909b6b106b_25)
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
                        value_27 = local_t2p_l3811_3d0f0b9db5_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3812_909b6b106b_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l3813_54c1e1b8cc_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l3813_54c1e1b8cc_31)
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
                    value_33 = local_t2p_l3813_54c1e1b8cc_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l3811_3d0f0b9db5_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l3812_909b6b106b_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l3810_4555cb7382_11.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("id_17842")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_43], 1))
                            local_t2p_l3814_710ed1b332_44 = _roots.bind(_Cell(value_44))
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
                        value_46 = _roots.keep(local_t2p_l3814_710ed1b332_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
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
                value_51 = local_t2p_l3810_4555cb7382_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l3799_11c504223d_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l3800_3cfd08c112_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l3801_67aa01617e_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l3802_9a035e759e_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l3803_409e33991c_4.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l3804_9fb21ab27d_5.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l3805_5e3206696f_6.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l3806_15eaeeb1c6_7.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3807_27974be12e_8.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l3808_832fb6602a_9.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l3809_177c7c6a7e_10.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                def value_75(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17828_18_2fafa53649(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture1.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture2.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture3.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture4.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture5.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture6.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture7.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture8.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture9.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture10.get()
                        value_97 = _Cell(value_96)
                        return value_75(value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17828_18_2fafa53649, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17828_18_2fafa53649), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_98 = _roots.keep(value_75(value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_dc4abb9409 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_dc4abb9409(state, local_t2p_l4063_58c8096e68_0, local_t2p_l4064_890c9803ea_1, local_t2p_l4065_f99ebb45b4_2, local_t2p_l4066_0900b02570_3, local_t2p_l4067_3b73f62dc8_4, local_t2p_l4068_ea3e576ffe_5, local_t2p_l4069_acbfb57b1f_6, local_t2p_l4070_40d2ace36c_7, local_t2p_l4071_2377af97a7_8, local_t2p_l4072_bce473fbbd_9, local_t2p_l4073_a82ea8eb1b_10, local_t2p_l4074_2aca6689d0_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_dc4abb9409"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_dc4abb9409, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_dc4abb9409:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_dc4abb9409 = True
    with state._heap.frame(state, (local_t2p_l4063_58c8096e68_0, local_t2p_l4064_890c9803ea_1, local_t2p_l4065_f99ebb45b4_2, local_t2p_l4066_0900b02570_3, local_t2p_l4067_3b73f62dc8_4, local_t2p_l4068_ea3e576ffe_5, local_t2p_l4069_acbfb57b1f_6, local_t2p_l4070_40d2ace36c_7, local_t2p_l4071_2377af97a7_8, local_t2p_l4072_bce473fbbd_9, local_t2p_l4073_a82ea8eb1b_10, local_t2p_l4074_2aca6689d0_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4074_2aca6689d0_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_14, value_16)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_3857cd040e = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_3857cd040e(state, local_t2p_l4339_a76bcf148f_0, local_t2p_l4340_f1f0a701ad_1, local_t2p_l4341_10865d4261_2, local_t2p_l4342_5c002719ae_3, local_t2p_l4343_330fc9791c_4, local_t2p_l4344_f58ade77d7_5, local_t2p_l4345_a9096d26d2_6, local_t2p_l4346_a752d5c676_7, local_t2p_l4347_62edc0081d_8, local_t2p_l4348_f56d93a151_9, local_t2p_l4349_47820b002c_10, local_t2p_l4350_b24e8bbbd6_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_3857cd040e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_3857cd040e, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_3857cd040e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_3857cd040e = True
    with state._heap.frame(state, (local_t2p_l4339_a76bcf148f_0, local_t2p_l4340_f1f0a701ad_1, local_t2p_l4341_10865d4261_2, local_t2p_l4342_5c002719ae_3, local_t2p_l4343_330fc9791c_4, local_t2p_l4344_f58ade77d7_5, local_t2p_l4345_a9096d26d2_6, local_t2p_l4346_a752d5c676_7, local_t2p_l4347_62edc0081d_8, local_t2p_l4348_f56d93a151_9, local_t2p_l4349_47820b002c_10, local_t2p_l4350_b24e8bbbd6_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4350_b24e8bbbd6_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4339_a76bcf148f_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4340_f1f0a701ad_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4341_10865d4261_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4342_5c002719ae_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4343_330fc9791c_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4344_f58ade77d7_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4345_a9096d26d2_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4346_a752d5c676_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4347_62edc0081d_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4348_f56d93a151_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4349_47820b002c_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_19_36918ef70e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture7.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture8.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture9.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture10.get()
                        value_59 = _Cell(value_58)
                        return value_37(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_19_36918ef70e, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_19_36918ef70e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_60 = _roots.keep(value_37(value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(1.0)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_14, value_61, value_62)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_6b1d6d93ae = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_6b1d6d93ae(state, local_t2p_l4388_72065f51d2_0, local_t2p_l4389_9358db11ee_1, local_t2p_l4390_a44832fefc_2, local_t2p_l4391_4cd8ebd8c6_3, local_t2p_l4392_eac7993259_4, local_t2p_l4393_24c99acb13_5, local_t2p_l4394_59d64e4a19_6, local_t2p_l4395_dfd8ef36df_7, local_t2p_l4396_912d7539aa_8, local_t2p_l4397_fa1a301610_9, local_t2p_l4398_d58d484934_10, local_t2p_l4399_5040843cd2_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_6b1d6d93ae"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_6b1d6d93ae, unit_2f7e39581062, unit_4546ae49b926, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_6b1d6d93ae:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_6b1d6d93ae = True
    with state._heap.frame(state, (local_t2p_l4388_72065f51d2_0, local_t2p_l4389_9358db11ee_1, local_t2p_l4390_a44832fefc_2, local_t2p_l4391_4cd8ebd8c6_3, local_t2p_l4392_eac7993259_4, local_t2p_l4393_24c99acb13_5, local_t2p_l4394_59d64e4a19_6, local_t2p_l4395_dfd8ef36df_7, local_t2p_l4396_912d7539aa_8, local_t2p_l4397_fa1a301610_9, local_t2p_l4398_d58d484934_10, local_t2p_l4399_5040843cd2_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4399_5040843cd2_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l4399_5040843cd2_11.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l4388_72065f51d2_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4389_9358db11ee_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l4390_a44832fefc_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l4391_4cd8ebd8c6_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l4392_eac7993259_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l4393_24c99acb13_5.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l4394_59d64e4a19_6.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l4395_dfd8ef36df_7.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l4396_912d7539aa_8.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l4397_fa1a301610_9.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l4398_d58d484934_10.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18342_19_49ec52719a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_43 = capture0.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture1.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture2.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture3.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture4.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture5.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture6.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture7.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture8.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture9.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture10.get()
                                value_64 = _Cell(value_63)
                                return value_42(value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18342_19_49ec52719a, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_18342_19_49ec52719a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_65 = _roots.keep(value_42(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_66)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l4399_5040843cd2_11.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l4388_72065f51d2_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l4389_9358db11ee_1.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l4390_a44832fefc_2.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l4391_4cd8ebd8c6_3.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l4392_eac7993259_4.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l4393_24c99acb13_5.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l4394_59d64e4a19_6.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l4395_dfd8ef36df_7.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l4396_912d7539aa_8.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l4397_fa1a301610_9.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l4398_d58d484934_10.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_19_7c670cbb23(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_93 = capture0.get()
                                value_94 = _Cell(value_93)
                                value_95 = capture1.get()
                                value_96 = _Cell(value_95)
                                value_97 = capture2.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture3.get()
                                value_100 = _Cell(value_99)
                                value_101 = capture4.get()
                                value_102 = _Cell(value_101)
                                value_103 = capture5.get()
                                value_104 = _Cell(value_103)
                                value_105 = capture6.get()
                                value_106 = _Cell(value_105)
                                value_107 = capture7.get()
                                value_108 = _Cell(value_107)
                                value_109 = capture8.get()
                                value_110 = _Cell(value_109)
                                value_111 = capture9.get()
                                value_112 = _Cell(value_111)
                                value_113 = capture10.get()
                                value_114 = _Cell(value_113)
                                return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114)
                            return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_19_7c670cbb23, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_18342_19_7c670cbb23), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_115 = _roots.keep(value_92(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_116)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_86337efd7f = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_86337efd7f(state, local_t2p_l4476_23648194d7_0, local_t2p_l4477_1aa4640785_1, local_t2p_l4478_01224fc9c7_2, local_t2p_l4479_edc4c70850_3, local_t2p_l4480_a0a6c8dd83_4, local_t2p_l4481_b2022ef107_5, local_t2p_l4482_a2d4d9a5e4_6, local_t2p_l4483_97db60f39c_7, local_t2p_l4484_89303c79b1_8, local_t2p_l4485_e420d978ed_9, local_t2p_l4486_f42f974e33_10, local_t2p_l4487_d5d5704fa8_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_86337efd7f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_86337efd7f, unit_06e791b0c2d8, unit_3d0c4d3b503e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_86337efd7f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_86337efd7f = True
    with state._heap.frame(state, (local_t2p_l4476_23648194d7_0, local_t2p_l4477_1aa4640785_1, local_t2p_l4478_01224fc9c7_2, local_t2p_l4479_edc4c70850_3, local_t2p_l4480_a0a6c8dd83_4, local_t2p_l4481_b2022ef107_5, local_t2p_l4482_a2d4d9a5e4_6, local_t2p_l4483_97db60f39c_7, local_t2p_l4484_89303c79b1_8, local_t2p_l4485_e420d978ed_9, local_t2p_l4486_f42f974e33_10, local_t2p_l4487_d5d5704fa8_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4487_d5d5704fa8_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4487_d5d5704fa8_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("@t2:async:19636:19646:arrayPattern")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_22)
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
                value_24 = local_t2p_l4487_d5d5704fa8_11.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4476_23648194d7_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4477_1aa4640785_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4478_01224fc9c7_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4479_edc4c70850_3.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4480_a0a6c8dd83_4.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4481_b2022ef107_5.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4482_a2d4d9a5e4_6.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4483_97db60f39c_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4484_89303c79b1_8.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4485_e420d978ed_9.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4486_f42f974e33_10.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_19_168e85f53e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_19_168e85f53e, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_19_168e85f53e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_71 = _roots.keep(value_48(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_72)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_93b7c0ddc5 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_93b7c0ddc5(state, local_t2p_l4706_d26c4d80d5_0, local_t2p_l4707_7b5755b1f8_1, local_t2p_l4708_4888775b1f_2, local_t2p_l4709_03d0440eea_3, local_t2p_l4710_fa9a7e8de7_4, local_t2p_l4711_05f245f3ff_5, local_t2p_l4712_e52cbd9c50_6, local_t2p_l4713_ac9138a00d_7, local_t2p_l4714_118e3aa40c_8, local_t2p_l4715_7f044388d8_9, local_t2p_l4716_a412701576_10, local_t2p_l4717_0464d5b07e_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_93b7c0ddc5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_93b7c0ddc5, unit_8312887ac02f, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_93b7c0ddc5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_93b7c0ddc5 = True
    with state._heap.frame(state, (local_t2p_l4706_d26c4d80d5_0, local_t2p_l4707_7b5755b1f8_1, local_t2p_l4708_4888775b1f_2, local_t2p_l4709_03d0440eea_3, local_t2p_l4710_fa9a7e8de7_4, local_t2p_l4711_05f245f3ff_5, local_t2p_l4712_e52cbd9c50_6, local_t2p_l4713_ac9138a00d_7, local_t2p_l4714_118e3aa40c_8, local_t2p_l4715_7f044388d8_9, local_t2p_l4716_a412701576_10, local_t2p_l4717_0464d5b07e_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4717_0464d5b07e_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l4717_0464d5b07e_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l4718_49d0d1953e_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l4718_49d0d1953e_17)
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
                        value_19 = local_t2p_l4718_49d0d1953e_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "create"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4719_5ee586551e_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4719_5ee586551e_24)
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
                        value_26 = local_t2p_l4718_49d0d1953e_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l4719_5ee586551e_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l4720_5dd22bb345_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l4720_5dd22bb345_30)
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
                    value_32 = local_t2p_l4720_5dd22bb345_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l4718_49d0d1953e_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l4719_5ee586551e_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l4717_0464d5b07e_11.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("loader_18406")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l4717_0464d5b07e_11.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell("row_18939")
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_44, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("id")
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _roots.keep(_Vector([value_42, value_50], 2))
                            local_t2p_l4721_dbe72a609c_51 = _roots.bind(_Cell(value_51))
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
                        value_53 = _roots.keep(local_t2p_l4721_dbe72a609c_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_58)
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
                value_60 = local_t2p_l4717_0464d5b07e_11.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l4706_d26c4d80d5_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l4707_7b5755b1f8_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l4708_4888775b1f_2.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l4709_03d0440eea_3.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l4710_fa9a7e8de7_4.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l4711_05f245f3ff_5.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l4712_e52cbd9c50_6.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l4713_ac9138a00d_7.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l4714_118e3aa40c_8.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l4715_7f044388d8_9.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l4716_a412701576_10.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                def value_84(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture1.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture2.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture3.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture4.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture5.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture6.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture7.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture8.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture9.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture10.get()
                        value_106 = _Cell(value_105)
                        return value_84(value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_19_238e5ead9b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_107 = _roots.keep(value_84(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83))
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_61, value_108)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_06444bbe6f = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_06444bbe6f(state, local_t2p_l4859_e5344d7d4f_0, local_t2p_l4860_678ff4e498_1, local_t2p_l4861_52fdc0f8e6_2, local_t2p_l4862_e63fd2945e_3, local_t2p_l4863_d0a4e54939_4, local_t2p_l4864_0bfcdc99e0_5, local_t2p_l4865_16bfa0e58b_6, local_t2p_l4866_f6f4008794_7, local_t2p_l4867_a8234e1415_8, local_t2p_l4868_19e87d6904_9, local_t2p_l4869_6e136328de_10, local_t2p_l4870_84406d2e43_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_06444bbe6f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_06444bbe6f, unit_8312887ac02f, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_06444bbe6f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_06444bbe6f = True
    with state._heap.frame(state, (local_t2p_l4859_e5344d7d4f_0, local_t2p_l4860_678ff4e498_1, local_t2p_l4861_52fdc0f8e6_2, local_t2p_l4862_e63fd2945e_3, local_t2p_l4863_d0a4e54939_4, local_t2p_l4864_0bfcdc99e0_5, local_t2p_l4865_16bfa0e58b_6, local_t2p_l4866_f6f4008794_7, local_t2p_l4867_a8234e1415_8, local_t2p_l4868_19e87d6904_9, local_t2p_l4869_6e136328de_10, local_t2p_l4870_84406d2e43_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4870_84406d2e43_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4859_e5344d7d4f_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4860_678ff4e498_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4861_52fdc0f8e6_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4862_e63fd2945e_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4863_d0a4e54939_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4864_0bfcdc99e0_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4865_16bfa0e58b_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4866_f6f4008794_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4867_a8234e1415_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4868_19e87d6904_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4869_6e136328de_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture6.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture7.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture8.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture9.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture10.get()
                        value_59 = _Cell(value_58)
                        return value_37(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_19_9587dafebf), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_60 = _roots.keep(value_37(value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_61)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3(state, local_t2p_l5268_78a9f2bc8d_0, local_t2p_l5269_bacc5a8eec_1, local_t2p_l5270_1ce7f4007f_2, local_t2p_l5271_a6c436366c_3, local_t2p_l5272_ab72693e83_4, local_t2p_l5273_e9a4ff7b9e_5, local_t2p_l5274_0229363fe6_6, local_t2p_l5275_c0d76c2377_7, local_t2p_l5276_a5364df75d_8, local_t2p_l5277_678277f275_9, local_t2p_l5278_658de29572_10, local_t2p_l5279_8a30aedec1_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3, unit_72981a21d3ff, unit_757fa30fdc3a, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_0ae83f85d3 = True
    with state._heap.frame(state, (local_t2p_l5268_78a9f2bc8d_0, local_t2p_l5269_bacc5a8eec_1, local_t2p_l5270_1ce7f4007f_2, local_t2p_l5271_a6c436366c_3, local_t2p_l5272_ab72693e83_4, local_t2p_l5273_e9a4ff7b9e_5, local_t2p_l5274_0229363fe6_6, local_t2p_l5275_c0d76c2377_7, local_t2p_l5276_a5364df75d_8, local_t2p_l5277_678277f275_9, local_t2p_l5278_658de29572_10, local_t2p_l5279_8a30aedec1_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5279_8a30aedec1_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5279_8a30aedec1_11.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l5268_78a9f2bc8d_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l5269_bacc5a8eec_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l5270_1ce7f4007f_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l5271_a6c436366c_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l5272_ab72693e83_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l5273_e9a4ff7b9e_5.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l5274_0229363fe6_6.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l5275_c0d76c2377_7.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l5276_a5364df75d_8.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l5277_678277f275_9.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l5278_658de29572_10.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18342_18_81f0531600(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_43 = capture0.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture1.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture2.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture3.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture4.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture5.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture6.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture7.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture8.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture9.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture10.get()
                                value_64 = _Cell(value_63)
                                return value_42(value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18342_18_81f0531600, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18342_18_81f0531600), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_65 = _roots.keep(value_42(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_66)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l5279_8a30aedec1_11.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l5268_78a9f2bc8d_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l5269_bacc5a8eec_1.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l5270_1ce7f4007f_2.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l5271_a6c436366c_3.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l5272_ab72693e83_4.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l5273_e9a4ff7b9e_5.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l5274_0229363fe6_6.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l5275_c0d76c2377_7.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l5276_a5364df75d_8.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l5277_678277f275_9.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l5278_658de29572_10.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_4e0d667bc7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_93 = capture0.get()
                                value_94 = _Cell(value_93)
                                value_95 = capture1.get()
                                value_96 = _Cell(value_95)
                                value_97 = capture2.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture3.get()
                                value_100 = _Cell(value_99)
                                value_101 = capture4.get()
                                value_102 = _Cell(value_101)
                                value_103 = capture5.get()
                                value_104 = _Cell(value_103)
                                value_105 = capture6.get()
                                value_106 = _Cell(value_105)
                                value_107 = capture7.get()
                                value_108 = _Cell(value_107)
                                value_109 = capture8.get()
                                value_110 = _Cell(value_109)
                                value_111 = capture9.get()
                                value_112 = _Cell(value_111)
                                value_113 = capture10.get()
                                value_114 = _Cell(value_113)
                                return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114)
                            return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_4e0d667bc7, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_4e0d667bc7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_115 = _roots.keep(value_92(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_116)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_a108d6b277 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_a108d6b277(state, local_t2p_l5392_2205f78db0_0, local_t2p_l5393_f2612dc4ca_1, local_t2p_l5394_ed45a0499f_2, local_t2p_l5395_08a1fa7216_3, local_t2p_l5396_bd98f7e079_4, local_t2p_l5397_63087eb68a_5, local_t2p_l5398_f9e606f104_6, local_t2p_l5399_12657310e2_7, local_t2p_l5400_d6adce28d5_8, local_t2p_l5401_7dca04b3ea_9, local_t2p_l5402_5a0717fd74_10, local_t2p_l5403_0e5704b1fc_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_a108d6b277"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_a108d6b277, unit_757fa30fdc3a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_a108d6b277:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_a108d6b277 = True
    with state._heap.frame(state, (local_t2p_l5392_2205f78db0_0, local_t2p_l5393_f2612dc4ca_1, local_t2p_l5394_ed45a0499f_2, local_t2p_l5395_08a1fa7216_3, local_t2p_l5396_bd98f7e079_4, local_t2p_l5397_63087eb68a_5, local_t2p_l5398_f9e606f104_6, local_t2p_l5399_12657310e2_7, local_t2p_l5400_d6adce28d5_8, local_t2p_l5401_7dca04b3ea_9, local_t2p_l5402_5a0717fd74_10, local_t2p_l5403_0e5704b1fc_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5403_0e5704b1fc_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5403_0e5704b1fc_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("wanted_18645")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l5404_0330b41095_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l5404_0330b41095_18)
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
                        value_20 = local_t2p_l5404_0330b41095_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "has"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l5405_f35f4adf76_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l5405_f35f4adf76_25)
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
                        value_27 = local_t2p_l5404_0330b41095_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5405_f35f4adf76_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l5406_cfa1b8bb64_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l5406_cfa1b8bb64_31)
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
                    value_33 = local_t2p_l5406_cfa1b8bb64_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l5404_0330b41095_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l5405_f35f4adf76_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l5403_0e5704b1fc_11.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("id_18705")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_43], 1))
                            local_t2p_l5407_60d74f8c91_44 = _roots.bind(_Cell(value_44))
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
                        value_46 = _roots.keep(local_t2p_l5407_60d74f8c91_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_51)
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
                value_53 = local_t2p_l5403_0e5704b1fc_11.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l5392_2205f78db0_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l5393_f2612dc4ca_1.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l5394_ed45a0499f_2.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l5395_08a1fa7216_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l5396_bd98f7e079_4.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l5397_63087eb68a_5.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l5398_f9e606f104_6.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l5399_12657310e2_7.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l5400_d6adce28d5_8.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l5401_7dca04b3ea_9.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l5402_5a0717fd74_10.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                def value_77(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_250dfd9b22(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_78 = capture0.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture1.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture2.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture3.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture4.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture5.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture6.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture7.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture8.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture9.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture10.get()
                        value_99 = _Cell(value_98)
                        return value_77(value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_250dfd9b22, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18342_18_250dfd9b22), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_100 = _roots.keep(value_77(value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_101)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_18681____a32ca04c04 = False
def fn_boot_1_script_src_mjs_t2p_fn_18681____a32ca04c04(state, local_t2p_l5576_be54368921_0, local_t2p_l5577_22c85c4af5_1, local_t2p_l5578_1de0706337_2, local_t2p_l5579_6d9e4dad30_3, local_t2p_l5580_8a3aef8676_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_18681____a32ca04c04"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_18681____a32ca04c04, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_18681____a32ca04c04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_fn_18681____a32ca04c04 = True
    with state._heap.frame(state, (local_t2p_l5576_be54368921_0, local_t2p_l5577_22c85c4af5_1, local_t2p_l5578_1de0706337_2, local_t2p_l5579_6d9e4dad30_3, local_t2p_l5580_8a3aef8676_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5580_8a3aef8676_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("id")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f(state, local_t2p_l5678_b7938bd5f6_0, local_t2p_l5679_d7e1479040_1, local_t2p_l5680_868d9b0f11_2, local_t2p_l5681_124d3cea00_3, local_t2p_l5682_7143edda30_4, local_t2p_l5683_3c258a8c52_5, local_t2p_l5684_beb70f5571_6, local_t2p_l5685_b4f7a9c9e9_7, local_t2p_l5686_2766533595_8, local_t2p_l5687_fbe5ea67c2_9, local_t2p_l5688_6015d4ddaa_10, local_t2p_l5689_32cc9d5671_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f, unit_72981a21d3ff, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f = True
    with state._heap.frame(state, (local_t2p_l5678_b7938bd5f6_0, local_t2p_l5679_d7e1479040_1, local_t2p_l5680_868d9b0f11_2, local_t2p_l5681_124d3cea00_3, local_t2p_l5682_7143edda30_4, local_t2p_l5683_3c258a8c52_5, local_t2p_l5684_beb70f5571_6, local_t2p_l5685_b4f7a9c9e9_7, local_t2p_l5686_2766533595_8, local_t2p_l5687_fbe5ea67c2_9, local_t2p_l5688_6015d4ddaa_10, local_t2p_l5689_32cc9d5671_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5689_32cc9d5671_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5689_32cc9d5671_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("desired")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_21)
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
                value_23 = local_t2p_l5689_32cc9d5671_11.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5678_b7938bd5f6_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5679_d7e1479040_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5680_868d9b0f11_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5681_124d3cea00_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5682_7143edda30_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5683_3c258a8c52_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5684_beb70f5571_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5685_b4f7a9c9e9_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5686_2766533595_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l5687_fbe5ea67c2_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l5688_6015d4ddaa_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18342_18_08d256eb27(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture3.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture4.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture5.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture6.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture7.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture8.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture9.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture10.get()
                        value_69 = _Cell(value_68)
                        return value_47(value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18342_18_08d256eb27, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_18342_18_08d256eb27), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_70 = _roots.keep(value_47(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46))
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_71)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_a55fa51870 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_a55fa51870(state, local_t2p_l5715_6357fedf31_0, local_t2p_l5716_d6ddb3ae01_1, local_t2p_l5717_64dff0aa67_2, local_t2p_l5718_3ad996c2d8_3, local_t2p_l5719_fb59bc1b55_4, local_t2p_l5720_0efffc9e60_5, local_t2p_l5721_a47ff63655_6, local_t2p_l5722_67c79b6fcf_7, local_t2p_l5723_15b036640d_8, local_t2p_l5724_40f57f0e77_9, local_t2p_l5725_44426f688c_10, local_t2p_l5726_ca97b8c932_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_a55fa51870"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_a55fa51870, unit_969820d42421, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_a55fa51870:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_a55fa51870 = True
    with state._heap.frame(state, (local_t2p_l5715_6357fedf31_0, local_t2p_l5716_d6ddb3ae01_1, local_t2p_l5717_64dff0aa67_2, local_t2p_l5718_3ad996c2d8_3, local_t2p_l5719_fb59bc1b55_4, local_t2p_l5720_0efffc9e60_5, local_t2p_l5721_a47ff63655_6, local_t2p_l5722_67c79b6fcf_7, local_t2p_l5723_15b036640d_8, local_t2p_l5724_40f57f0e77_9, local_t2p_l5725_44426f688c_10, local_t2p_l5726_ca97b8c932_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5726_ca97b8c932_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5726_ca97b8c932_11.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l5715_6357fedf31_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l5716_d6ddb3ae01_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l5717_64dff0aa67_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l5718_3ad996c2d8_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l5719_fb59bc1b55_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l5720_0efffc9e60_5.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l5721_a47ff63655_6.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l5722_67c79b6fcf_7.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l5723_15b036640d_8.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l5724_40f57f0e77_9.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l5725_44426f688c_10.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_43 = capture0.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture1.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture2.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture3.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture4.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture5.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture6.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture7.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture8.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture9.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture10.get()
                                value_64 = _Cell(value_63)
                                return value_42(value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_65 = _roots.keep(value_42(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_66)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l5726_ca97b8c932_11.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l5715_6357fedf31_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l5716_d6ddb3ae01_1.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l5717_64dff0aa67_2.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l5718_3ad996c2d8_3.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l5719_fb59bc1b55_4.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l5720_0efffc9e60_5.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l5721_a47ff63655_6.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l5722_67c79b6fcf_7.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l5723_15b036640d_8.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l5724_40f57f0e77_9.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l5725_44426f688c_10.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_93 = capture0.get()
                                value_94 = _Cell(value_93)
                                value_95 = capture1.get()
                                value_96 = _Cell(value_95)
                                value_97 = capture2.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture3.get()
                                value_100 = _Cell(value_99)
                                value_101 = capture4.get()
                                value_102 = _Cell(value_101)
                                value_103 = capture5.get()
                                value_104 = _Cell(value_103)
                                value_105 = capture6.get()
                                value_106 = _Cell(value_105)
                                value_107 = capture7.get()
                                value_108 = _Cell(value_107)
                                value_109 = capture8.get()
                                value_110 = _Cell(value_109)
                                value_111 = capture9.get()
                                value_112 = _Cell(value_111)
                                value_113 = capture10.get()
                                value_114 = _Cell(value_113)
                                return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114)
                            return _Function(fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_18342_18_3e0c475a3f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_115 = _roots.keep(value_92(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_116)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_20301____f05589b90c = False
def fn_boot_1_script_src_mjs_t2p_fn_20301____f05589b90c(state, local_t2p_l5921_13e3f0a304_0, local_t2p_l5922_2d5997253b_1, local_t2p_l5923_cbca1359a0_2, local_t2p_l5924_c599b6762f_3, local_t2p_l5925_b287a1278d_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_20301____f05589b90c"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_20301____f05589b90c, unit_232313f05355, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_20301____f05589b90c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_20301____f05589b90c = True
    with state._heap.frame(state, (local_t2p_l5921_13e3f0a304_0, local_t2p_l5922_2d5997253b_1, local_t2p_l5923_cbca1359a0_2, local_t2p_l5924_c599b6762f_3, local_t2p_l5925_b287a1278d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l5922_2d5997253b_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l5926_760e19495c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l5926_760e19495c_8)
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
                        value_10 = local_t2p_l5926_760e19495c_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "remove"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l5927_4c57a17ab5_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l5927_4c57a17ab5_15)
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
                        value_17 = local_t2p_l5926_760e19495c_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l5927_4c57a17ab5_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l5928_7e6904a013_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l5928_7e6904a013_21)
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
                    value_23 = local_t2p_l5928_7e6904a013_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l5926_760e19495c_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5927_4c57a17ab5_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = _Vector([], 0)
                            local_t2p_l5929_46f9a87d74_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l5929_46f9a87d74_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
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
                value_36 = local_t2p_l5921_13e3f0a304_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = _Vector([], 0)
                        local_t2p_l5930_7dd4ae37e9_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l5930_7dd4ae37e9_40)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("resolve")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_37, value_39, value_44, value_45, value_46)
                _stmt_stack[-1].append(value_47)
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_20188____14734bf3c2 = False
def fn_boot_1_script_src_mjs_t2p_fn_20188____14734bf3c2(state, local_t2p_l5956_10c42a55f1_0, local_t2p_l5957_f9877b8d1f_1, local_t2p_l5958_5271bf52e9_2, local_t2p_l5959_1dca8df7aa_3, local_t2p_l5960_a70fdb23dd_4, local_t2p_l5961_2856949c0f_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_20188____14734bf3c2"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_20188____14734bf3c2, unit_35b2ee1751ba, unit_3d0c4d3b503e, unit_4546ae49b926, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_20188____14734bf3c2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_20188____14734bf3c2 = True
    with state._heap.frame(state, (local_t2p_l5956_10c42a55f1_0, local_t2p_l5957_f9877b8d1f_1, local_t2p_l5958_5271bf52e9_2, local_t2p_l5959_1dca8df7aa_3, local_t2p_l5960_a70fdb23dd_4, local_t2p_l5961_2856949c0f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("el")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l5962_3131b4056c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l5962_3131b4056c_9)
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
                value_11 = local_t2p_l5962_3131b4056c_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("document")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l5963_b327ef9474_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l5963_b327ef9474_15)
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
                        value_17 = local_t2p_l5963_b327ef9474_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "createElement"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l5964_5252a72e41_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l5964_5252a72e41_22)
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
                        value_24 = local_t2p_l5963_b327ef9474_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l5964_5252a72e41_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l5965_b4a89edd86_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l5965_b4a89edd86_28)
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
                    value_30 = local_t2p_l5965_b4a89edd86_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l5963_b327ef9474_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l5964_5252a72e41_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = "script"
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_38], 1)
                            local_t2p_l5966_7f7ca26921_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l5966_7f7ca26921_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_46)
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
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l5962_3131b4056c_9
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l5967_25ba0be8a3_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l5967_25ba0be8a3_50)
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
                        value_52 = "async"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        local_t2p_l5968_9e22c16559_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l5968_9e22c16559_53)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_55 = True
                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                            local_t2p_l5969_4795cee7dc_56 = value_56
                            _roots.scopes[-1].append(local_t2p_l5969_4795cee7dc_56)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l5967_25ba0be8a3_50
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l5968_9e22c16559_53
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l5969_4795cee7dc_56
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(True)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_59, value_61, value_63, value_64)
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
                        value_66 = local_t2p_l5969_4795cee7dc_56
                        value_67 = value_66
                    value_68 = _roots.keep(value_67)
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
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l5962_3131b4056c_9
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l5970_e544bf8cf1_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l5970_e544bf8cf1_71)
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
                        value_73 = "src"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                        local_t2p_l5971_03c2df4a55_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l5971_03c2df4a55_74)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_76 = local_t2p_l5956_10c42a55f1_0.get()
                            local_t2p_l5972_b3138b084e_76 = value_76
                            _roots.scopes[-1].append(local_t2p_l5972_b3138b084e_76)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_78 = local_t2p_l5970_e544bf8cf1_71
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l5971_03c2df4a55_74
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l5972_b3138b084e_76
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(True)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_79, value_81, value_83, value_84)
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
                        value_86 = local_t2p_l5972_b3138b084e_76
                        value_87 = value_86
                    value_88 = _roots.keep(value_87)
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
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l5962_3131b4056c_9
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                        _stmt_stack[-1].append(value_91)
                        local_t2p_l5973_7c4a397123_91 = value_91
                        _roots.scopes[-1].append(local_t2p_l5973_7c4a397123_91)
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
                        value_93 = local_t2p_l5973_7c4a397123_91
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = "addEventListener"
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_94, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l5974_967a59fc68_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l5974_967a59fc68_98)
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
                        value_100 = local_t2p_l5973_7c4a397123_91
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l5974_967a59fc68_98
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_101, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l5975_3865175715_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l5975_3865175715_104)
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
                    value_106 = local_t2p_l5975_3865175715_104
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = local_t2p_l5973_7c4a397123_91
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = local_t2p_l5974_967a59fc68_98
                    value_111 = _Cell(value_110)
                    _stmt_stack[-1].append(value_111)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_112 = "load"
                            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell("")
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(0.0)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell("()=>{el.remove();resolve()}")
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(False)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(True)
                            _stmt_stack[-1].append(value_119)
                            value_120 = local_t2p_l5960_a70fdb23dd_4.get()
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l5962_3131b4056c_9
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            def value_124(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_call_20301____c55970e7fb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_125 = capture0.get()
                                    value_126 = _storage._copy_e18b50ad06c684(value_125, True)
                                    value_127 = _Cell(value_126)
                                    value_128 = capture1.get()
                                    value_129 = _Cell(value_128)
                                    return value_124(value_127, value_129)
                                return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_call_20301____c55970e7fb, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_call_20301____c55970e7fb), (state, capture0, capture1,))
                            value_130 = _roots.keep(value_124(value_121, value_123))
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_115, value_116, value_117, value_118, value_119, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_134)
                                    local_t2p_l5976_410e1721be_134 = value_134
                                    _roots.scopes[-1].append(local_t2p_l5976_410e1721be_134)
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
                                    value_136 = local_t2p_l5976_410e1721be_134
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell("once")
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = True
                                    value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_139,))
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_137, value_138, value_141)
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
                                value_143 = local_t2p_l5976_410e1721be_134
                                value_144 = value_143
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _roots.keep(_Vector([value_114, value_133, value_145], 3))
                            local_t2p_l5977_d3ed0bff35_146 = _roots.bind(_Cell(value_146))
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
                        value_148 = _roots.keep(local_t2p_l5977_d3ed0bff35_146)
                        value_149 = value_148
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_107, value_109, value_111, value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = value_151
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
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l5962_3131b4056c_9
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154)
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l5978_56a1bc7a6a_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l5978_56a1bc7a6a_155)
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
                        value_157 = local_t2p_l5978_56a1bc7a6a_155
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = "addEventListener"
                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                        _stmt_stack[-1].append(value_162)
                        local_t2p_l5979_55e36d5a83_162 = value_162
                        _roots.scopes[-1].append(local_t2p_l5979_55e36d5a83_162)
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
                        value_164 = local_t2p_l5978_56a1bc7a6a_155
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l5979_55e36d5a83_162
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                        _stmt_stack[-1].append(value_168)
                        local_t2p_l5980_bb1e8b1e2e_168 = value_168
                        _roots.scopes[-1].append(local_t2p_l5980_bb1e8b1e2e_168)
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
                    value_170 = local_t2p_l5980_bb1e8b1e2e_168
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = local_t2p_l5978_56a1bc7a6a_155
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = local_t2p_l5979_55e36d5a83_162
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_176 = "error"
                            value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell("")
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(0.0)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell("()=>{el.remove();reject(new Error(`client-modules: bundle script ${url} failed to load`))}")
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(True)
                            _stmt_stack[-1].append(value_183)
                            value_184 = local_t2p_l5956_10c42a55f1_0.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = local_t2p_l5961_2856949c0f_5.get()
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = local_t2p_l5962_3131b4056c_9
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            def value_190(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_20370____0f8903ad28(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_191 = capture0.get()
                                    value_192 = _storage._copy_e18b50ad06c684(value_191, True)
                                    value_193 = _Cell(value_192)
                                    value_194 = capture1.get()
                                    value_195 = _storage._copy_e18b50ad06c684(value_194, True)
                                    value_196 = _Cell(value_195)
                                    value_197 = capture2.get()
                                    value_198 = _Cell(value_197)
                                    return value_190(value_193, value_196, value_198)
                                return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_20370____0f8903ad28, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_20370____0f8903ad28), (state, capture0, capture1, capture2,))
                            value_199 = _roots.keep(value_190(value_185, value_187, value_189))
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_179, value_180, value_181, value_182, value_183, value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_203 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_203)
                                    local_t2p_l5981_8efec676e1_203 = value_203
                                    _roots.scopes[-1].append(local_t2p_l5981_8efec676e1_203)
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
                                    value_205 = local_t2p_l5981_8efec676e1_203
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell("once")
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = True
                                    value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_208,))
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_206, value_207, value_210)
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
                                value_212 = local_t2p_l5981_8efec676e1_203
                                value_213 = value_212
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = _roots.keep(_Vector([value_178, value_202, value_214], 3))
                            local_t2p_l5982_678ddbcc4e_215 = _roots.bind(_Cell(value_215))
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
                        value_217 = _roots.keep(local_t2p_l5982_678ddbcc4e_215)
                        value_218 = value_217
                    value_219 = _Cell(value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_219)
                    _stmt_stack[-1].append(value_220)
                    value_221 = value_220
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
                    _stmt_stack.append([])
                    try:
                        value_222 = _Cell("document")
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(True)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell("head")
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_225, value_226)
                        _stmt_stack[-1].append(value_227)
                        local_t2p_l5983_6fbd2141ac_227 = value_227
                        _roots.scopes[-1].append(local_t2p_l5983_6fbd2141ac_227)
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
                        value_229 = local_t2p_l5983_6fbd2141ac_227
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = "append"
                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_230, value_233)
                        _stmt_stack[-1].append(value_234)
                        local_t2p_l5984_6572706a56_234 = value_234
                        _roots.scopes[-1].append(local_t2p_l5984_6572706a56_234)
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
                        value_236 = local_t2p_l5983_6fbd2141ac_227
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = local_t2p_l5984_6572706a56_234
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_237, value_239)
                        _stmt_stack[-1].append(value_240)
                        local_t2p_l5985_e6df553854_240 = value_240
                        _roots.scopes[-1].append(local_t2p_l5985_e6df553854_240)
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
                    value_242 = local_t2p_l5985_e6df553854_240
                    value_243 = _Cell(value_242)
                    _stmt_stack[-1].append(value_243)
                    value_244 = local_t2p_l5983_6fbd2141ac_227
                    value_245 = _Cell(value_244)
                    _stmt_stack[-1].append(value_245)
                    value_246 = local_t2p_l5984_6572706a56_234
                    value_247 = _Cell(value_246)
                    _stmt_stack[-1].append(value_247)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_248 = local_t2p_l5962_3131b4056c_9
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = _roots.keep(_Vector([value_251], 1))
                            local_t2p_l5986_d85da8b072_252 = _roots.bind(_Cell(value_252))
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
                        value_254 = _roots.keep(local_t2p_l5986_d85da8b072_252)
                        value_255 = value_254
                    value_256 = _Cell(value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_243, value_245, value_247, value_256)
                    _stmt_stack[-1].append(value_257)
                    value_258 = value_257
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
                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_259)
                return value_259
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_20171____27e40dc709 = False
def fn_boot_1_script_src_mjs_t2p_call_20171____27e40dc709(state, local_t2p_l5997_1a80ab9b49_0, local_t2p_l5998_2e41904fb1_1, local_t2p_l5999_c18e8be443_2, local_t2p_l6000_387b0aad9f_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_20171____27e40dc709"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_20171____27e40dc709, unit_969820d42421, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_20171____27e40dc709:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_20171____27e40dc709 = True
    with state._heap.frame(state, (local_t2p_l5997_1a80ab9b49_0, local_t2p_l5998_2e41904fb1_1, local_t2p_l5999_c18e8be443_2, local_t2p_l6000_387b0aad9f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6000_387b0aad9f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5997_1a80ab9b49_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5998_2e41904fb1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6000_387b0aad9f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_969820d42421.fn_boot_1_script_src_mjs_t2p_fn_20171____f282f981f3(state, value_6, value_8, value_10, value_15)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_20862____8ffef9685e = False
def fn_boot_1_script_src_mjs_t2p_call_20862____8ffef9685e(state, local_t2p_l6028_e91cc4b31b_0, local_t2p_l6029_0ad33225ae_1, local_t2p_l6030_af92ac0fac_2, local_t2p_l6031_f937c749e4_3, local_t2p_l6032_392143a743_4, local_t2p_l6033_d3d4feccfe_5, local_t2p_l6034_8a60659975_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_20862____8ffef9685e"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_20862____8ffef9685e, unit_4546ae49b926
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_20862____8ffef9685e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        _linked_fn_boot_1_script_src_mjs_t2p_call_20862____8ffef9685e = True
    with state._heap.frame(state, (local_t2p_l6028_e91cc4b31b_0, local_t2p_l6029_0ad33225ae_1, local_t2p_l6030_af92ac0fac_2, local_t2p_l6031_f937c749e4_3, local_t2p_l6032_392143a743_4, local_t2p_l6033_d3d4feccfe_5, local_t2p_l6034_8a60659975_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6028_e91cc4b31b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6029_0ad33225ae_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6030_af92ac0fac_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6034_8a60659975_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6031_f937c749e4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l6032_392143a743_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_fn_20862____b6f18d0f50(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398 = False
def fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398(state, local_t2p_l6057_e8fd1d649a_0, local_t2p_l6058_64d7e981f6_1, local_t2p_l6059_1f50684063_2, local_t2p_l6060_dd41777e4d_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398, unit_58ae29564c0d, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398 = True
    with state._heap.frame(state, (local_t2p_l6057_e8fd1d649a_0, local_t2p_l6058_64d7e981f6_1, local_t2p_l6059_1f50684063_2, local_t2p_l6060_dd41777e4d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6057_e8fd1d649a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6058_64d7e981f6_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6059_1f50684063_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6060_dd41777e4d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_method_20652___25c818b085(state, value_6, value_8, value_10, value_15)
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

_linked_fn_boot_1_script_src_mjs_t2p_ctor_20521____f3dc5f6887 = False
def fn_boot_1_script_src_mjs_t2p_ctor_20521____f3dc5f6887(state, local_t2p_l6092_e282043a72_0, local_t2p_l6093_ac2795d0bb_1, local_t2p_l6094_7567dd8217_2, local_t2p_l6095_d50eb45877_3, local_t2p_l6096_609bb63cac_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_ctor_20521____f3dc5f6887"
    global _linked_fn_boot_1_script_src_mjs_t2p_ctor_20521____f3dc5f6887, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_ctor_20521____f3dc5f6887:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_ctor_20521____f3dc5f6887 = True
    with state._heap.frame(state, (local_t2p_l6092_e282043a72_0, local_t2p_l6093_ac2795d0bb_1, local_t2p_l6094_7567dd8217_2, local_t2p_l6095_d50eb45877_3, local_t2p_l6096_609bb63cac_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l6095_d50eb45877_3.get()
                        local_t2p_l6097_ca53349082_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l6097_ca53349082_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l6097_ca53349082_6
                    value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
                    if value_10:
                        value_12 = local_t2p_l6093_ac2795d0bb_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_11 = value_14
                    else:
                        value_15 = local_t2p_l6097_ca53349082_6
                        value_11 = value_15
                    value_16 = _roots.keep(value_11)
                local_t2p_l6098_3712792727_16 = value_16
                _roots.scopes[-1].append(local_t2p_l6098_3712792727_16)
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
                value_18 = local_t2p_l6094_7567dd8217_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("loadBundle")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_19, value_20, value_22)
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
                value_24 = local_t2p_l6094_7567dd8217_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("id")
                _stmt_stack[-1].append(value_26)
                value_27 = "main"
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_25, value_26, value_29)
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
                value_31 = local_t2p_l6094_7567dd8217_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("pending")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("Set")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                with _roots.heap.scope_context:
                    try:
                        value_38 = _Vector([], 0)
                        local_t2p_l6099_575e49f4e9_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l6099_575e49f4e9_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_37, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_32, value_33, value_44)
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
                value_46 = local_t2p_l6094_7567dd8217_2.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("closed")
                _stmt_stack[-1].append(value_48)
                value_49 = False
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_47, value_48, value_51)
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
                value_53 = local_t2p_l6094_7567dd8217_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("disposal")
                _stmt_stack[-1].append(value_55)
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_54, value_55, value_57)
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
                    try:
                        value_59 = local_t2p_l6094_7567dd8217_2.get()
                        local_t2p_l6100_4ba4fe029d_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l6100_4ba4fe029d_59)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_61 = "loadBundle"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        local_t2p_l6101_7473927bed_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l6101_7473927bed_62)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_64 = local_t2p_l6098_3712792727_16
                            local_t2p_l6102_1af089d6f2_64 = value_64
                            _roots.scopes[-1].append(local_t2p_l6102_1af089d6f2_64)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_66 = local_t2p_l6100_4ba4fe029d_59
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l6101_7473927bed_62
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l6102_1af089d6f2_64
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(True)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_67, value_69, value_71, value_72)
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
                        value_74 = local_t2p_l6102_1af089d6f2_64
                        value_75 = value_74
                    value_76 = _roots.keep(value_75)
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
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_77)
                return value_77
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_class_expressi_0375294cda = False
def fn_boot_1_script_src_mjs_t2p_class_expressi_0375294cda(state, local_t2p_l6108_532e53e20a_0):
    "Generated function: fn_boot_1_script_src_mjs_t2p_class_expressi_0375294cda"
    global _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_0375294cda, unit_2a1fc5025fbf, unit_72981a21d3ff, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_0375294cda:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_0375294cda = True
    with state._heap.frame(state, (local_t2p_l6108_532e53e20a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = _Cell("MainScriptRealm")
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_2, value_3)
                        _stmt_stack[-1].append(value_4)
                        local_t2p_l6109_7099d6f3b3_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l6109_7099d6f3b3_4)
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
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l6110_4d36935e90_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l6110_4d36935e90_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("MainScriptRealm")
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l6109_7099d6f3b3_4
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l6108_532e53e20a_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_construct_2052_e2c9ea67da(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_14 = capture0.get()
                                value_15 = _Cell(value_14)
                                value_16 = capture1.get()
                                value_17 = _Cell(value_16)
                                return value_13(value_15, value_17)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_construct_2052_e2c9ea67da, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_construct_2052_e2c9ea67da), (state, capture0, capture1,))
                        value_18 = _roots.keep(value_13(value_10, value_12))
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6110_4d36935e90_6
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_8, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l6111_7005512955_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l6111_7005512955_22)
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
                        value_24 = local_t2p_l6111_7005512955_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("prototype")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l6112_6a415bfeb4_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l6112_6a415bfeb4_27)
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
                        value_29 = local_t2p_l6112_6a415bfeb4_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("execute")
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("execute")
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(1.0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l6109_7099d6f3b3_4
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l6108_532e53e20a_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        def value_38(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                return value_38(value_40, value_42)
                            return _Function(fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_call_20652____695a1d0398), (state, capture0, capture1,))
                        value_43 = _roots.keep(value_38(value_35, value_37))
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_32, value_33, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_30, value_31, value_46)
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
                        value_48 = local_t2p_l6112_6a415bfeb4_27
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("dispose")
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("dispose")
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(0.0)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l6109_7099d6f3b3_4
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l6108_532e53e20a_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        def value_57(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_20907____7bd57ca735(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_58 = capture0.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture1.get()
                                value_61 = _Cell(value_60)
                                return value_57(value_59, value_61)
                            return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_20907____7bd57ca735, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_20907____7bd57ca735), (state, capture0, capture1,))
                        value_62 = _roots.keep(value_57(value_54, value_56))
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_51, value_52, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_49, value_50, value_65)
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
                        value_67 = local_t2p_l6109_7099d6f3b3_4
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l6111_7005512955_22
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_70)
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
                    value_72 = local_t2p_l6111_7005512955_22
                    value_73 = value_72
                _roots.operands[0].append(value_73)
                return value_73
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_54da858cbf = False
def fn_boot_1_script_src_mjs_t2p_async_25225_25_54da858cbf(state, local_t2p_l6726_237bcb7ee3_0, local_t2p_l6727_76c29c5e5e_1, local_t2p_l6728_f453f63465_2, local_t2p_l6729_6d2187235c_3, local_t2p_l6730_a396e41544_4, local_t2p_l6731_e039867fe4_5, local_t2p_l6732_1f2bf46478_6, local_t2p_l6733_e0b60e0664_7, local_t2p_l6734_eecfc4451d_8, local_t2p_l6735_6cb48b2264_9, local_t2p_l6736_4386d38628_10, local_t2p_l6737_ec57f7d777_11, local_t2p_l6738_d3a33f0bda_12, local_t2p_l6739_0b9a91bdd3_13, local_t2p_l6740_31dbc6fa04_14, local_t2p_l6741_0cdf7f602c_15, local_t2p_l6742_d0b0b8387d_16, local_t2p_l6743_583437e1f1_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25225_25_54da858cbf"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_54da858cbf, unit_2a1fc5025fbf, unit_3d0c4d3b503e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_54da858cbf:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_54da858cbf = True
    with state._heap.frame(state, (local_t2p_l6726_237bcb7ee3_0, local_t2p_l6727_76c29c5e5e_1, local_t2p_l6728_f453f63465_2, local_t2p_l6729_6d2187235c_3, local_t2p_l6730_a396e41544_4, local_t2p_l6731_e039867fe4_5, local_t2p_l6732_1f2bf46478_6, local_t2p_l6733_e0b60e0664_7, local_t2p_l6734_eecfc4451d_8, local_t2p_l6735_6cb48b2264_9, local_t2p_l6736_4386d38628_10, local_t2p_l6737_ec57f7d777_11, local_t2p_l6738_d3a33f0bda_12, local_t2p_l6739_0b9a91bdd3_13, local_t2p_l6740_31dbc6fa04_14, local_t2p_l6741_0cdf7f602c_15, local_t2p_l6742_d0b0b8387d_16, local_t2p_l6743_583437e1f1_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6743_583437e1f1_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6743_583437e1f1_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:25240:25255:arrayPattern")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(0.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_28)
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
                value_30 = local_t2p_l6743_583437e1f1_17.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l6726_237bcb7ee3_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l6727_76c29c5e5e_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l6728_f453f63465_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l6729_6d2187235c_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l6730_a396e41544_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l6731_e039867fe4_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l6732_1f2bf46478_6.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l6733_e0b60e0664_7.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l6734_eecfc4451d_8.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l6735_6cb48b2264_9.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l6736_4386d38628_10.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l6737_ec57f7d777_11.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l6738_d3a33f0bda_12.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l6739_0b9a91bdd3_13.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l6740_31dbc6fa04_14.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l6741_0cdf7f602c_15.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l6742_d0b0b8387d_16.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_713ebf10e1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture2.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture3.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture4.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture5.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture6.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture7.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture8.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture9.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture10.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture11.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture12.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture13.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture14.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture15.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture16.get()
                        value_100 = _Cell(value_99)
                        return value_66(value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_713ebf10e1, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_713ebf10e1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_101 = _roots.keep(value_66(value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65))
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_102)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725 = False
def fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725(state, local_t2p_l7440_12424e91b4_0, local_t2p_l7441_cca4d57103_1, local_t2p_l7442_fcea71593c_2, local_t2p_l7443_1050349fa0_3, local_t2p_l7444_d91370baf8_4, local_t2p_l7445_613bd1c8c8_5, local_t2p_l7446_e7369aab17_6, local_t2p_l7447_2715c73919_7, local_t2p_l7448_557152ab7f_8, local_t2p_l7449_7755ebefec_9, local_t2p_l7450_d42bf9bcdd_10, local_t2p_l7451_91bf4d0743_11, local_t2p_l7452_663e6689e6_12, local_t2p_l7453_cba9a47d44_13, local_t2p_l7454_231733d3f2_14, local_t2p_l7455_42fb9f4f7a_15, local_t2p_l7456_eaf9096689_16, local_t2p_l7457_070e103d41_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725, unit_232313f05355, unit_4546ae49b926, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_d96fc7d725 = True
    with state._heap.frame(state, (local_t2p_l7440_12424e91b4_0, local_t2p_l7441_cca4d57103_1, local_t2p_l7442_fcea71593c_2, local_t2p_l7443_1050349fa0_3, local_t2p_l7444_d91370baf8_4, local_t2p_l7445_613bd1c8c8_5, local_t2p_l7446_e7369aab17_6, local_t2p_l7447_2715c73919_7, local_t2p_l7448_557152ab7f_8, local_t2p_l7449_7755ebefec_9, local_t2p_l7450_d42bf9bcdd_10, local_t2p_l7451_91bf4d0743_11, local_t2p_l7452_663e6689e6_12, local_t2p_l7453_cba9a47d44_13, local_t2p_l7454_231733d3f2_14, local_t2p_l7455_42fb9f4f7a_15, local_t2p_l7456_eaf9096689_16, local_t2p_l7457_070e103d41_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7457_070e103d41_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l7457_070e103d41_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l7458_f8ba01c54d_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l7458_f8ba01c54d_23)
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
                        value_25 = local_t2p_l7458_f8ba01c54d_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "arriveChunks"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l7459_97e8b7cce6_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l7459_97e8b7cce6_30)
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
                        value_32 = local_t2p_l7458_f8ba01c54d_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l7459_97e8b7cce6_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l7460_2d0dc16a4d_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l7460_2d0dc16a4d_36)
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
                    value_38 = local_t2p_l7460_2d0dc16a4d_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l7458_f8ba01c54d_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l7459_97e8b7cce6_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l7457_070e103d41_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("row_28489")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l7453_cba9a47d44_13.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l7457_070e103d41_17.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("deps_28529")
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_59, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = "\""
                                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l7457_070e103d41_17.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("row_28489")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_67, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("id")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = "\""
                                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_75, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_65, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _roots.keep(_Vector([value_62, value_82], 2))
                                    local_t2p_l7461_46f7ee0af7_83 = _roots.bind(_Cell(value_83))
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
                                value_85 = _roots.keep(local_t2p_l7461_46f7ee0af7_83)
                                value_86 = value_85
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell("chunkFilesOf")
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(True)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_55, value_57, value_87, value_88, value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l7457_070e103d41_17.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell("generation_28606")
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_93, value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _roots.keep(_Vector([value_51, value_91, value_96], 3))
                            local_t2p_l7462_1ff55dc852_97 = _roots.bind(_Cell(value_97))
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
                        value_99 = _roots.keep(local_t2p_l7462_1ff55dc852_97)
                        value_100 = value_99
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_104)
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
                value_106 = local_t2p_l7457_070e103d41_17.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l7440_12424e91b4_0.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l7441_cca4d57103_1.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l7442_fcea71593c_2.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l7443_1050349fa0_3.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l7444_d91370baf8_4.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l7445_613bd1c8c8_5.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l7446_e7369aab17_6.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l7447_2715c73919_7.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l7448_557152ab7f_8.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l7449_7755ebefec_9.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l7450_d42bf9bcdd_10.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l7451_91bf4d0743_11.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l7452_663e6689e6_12.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l7453_cba9a47d44_13.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l7454_231733d3f2_14.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l7455_42fb9f4f7a_15.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = local_t2p_l7456_eaf9096689_16.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                def value_142(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28482_28_2d83c4b9db(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_143 = capture0.get()
                        value_144 = _Cell(value_143)
                        value_145 = capture1.get()
                        value_146 = _Cell(value_145)
                        value_147 = capture2.get()
                        value_148 = _Cell(value_147)
                        value_149 = capture3.get()
                        value_150 = _Cell(value_149)
                        value_151 = capture4.get()
                        value_152 = _Cell(value_151)
                        value_153 = capture5.get()
                        value_154 = _Cell(value_153)
                        value_155 = capture6.get()
                        value_156 = _Cell(value_155)
                        value_157 = capture7.get()
                        value_158 = _Cell(value_157)
                        value_159 = capture8.get()
                        value_160 = _Cell(value_159)
                        value_161 = capture9.get()
                        value_162 = _Cell(value_161)
                        value_163 = capture10.get()
                        value_164 = _Cell(value_163)
                        value_165 = capture11.get()
                        value_166 = _Cell(value_165)
                        value_167 = capture12.get()
                        value_168 = _Cell(value_167)
                        value_169 = capture13.get()
                        value_170 = _Cell(value_169)
                        value_171 = capture14.get()
                        value_172 = _Cell(value_171)
                        value_173 = capture15.get()
                        value_174 = _Cell(value_173)
                        value_175 = capture16.get()
                        value_176 = _Cell(value_175)
                        return value_142(value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168, value_170, value_172, value_174, value_176)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28482_28_2d83c4b9db, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_28482_28_2d83c4b9db), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_177 = _roots.keep(value_142(value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141))
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_107, value_178)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d(state, local_t2p_l8047_06e5ef0c0f_0, local_t2p_l8048_03f529ab2e_1, local_t2p_l8049_e5dd5883e7_2, local_t2p_l8050_81a0df839e_3, local_t2p_l8051_0a4b56c880_4, local_t2p_l8052_34b7fbb029_5, local_t2p_l8053_899a3befe5_6, local_t2p_l8054_9a0c3feb05_7, local_t2p_l8055_b323ae9f46_8, local_t2p_l8056_69d0a8fc93_9, local_t2p_l8057_debb867ce3_10, local_t2p_l8058_a9ce544794_11, local_t2p_l8059_1af47646b7_12, local_t2p_l8060_7747c679ad_13, local_t2p_l8061_704f8762e1_14, local_t2p_l8062_6831ee8103_15, local_t2p_l8063_6712e6817b_16, local_t2p_l8064_b3746c63d8_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d = True
    with state._heap.frame(state, (local_t2p_l8047_06e5ef0c0f_0, local_t2p_l8048_03f529ab2e_1, local_t2p_l8049_e5dd5883e7_2, local_t2p_l8050_81a0df839e_3, local_t2p_l8051_0a4b56c880_4, local_t2p_l8052_34b7fbb029_5, local_t2p_l8053_899a3befe5_6, local_t2p_l8054_9a0c3feb05_7, local_t2p_l8055_b323ae9f46_8, local_t2p_l8056_69d0a8fc93_9, local_t2p_l8057_debb867ce3_10, local_t2p_l8058_a9ce544794_11, local_t2p_l8059_1af47646b7_12, local_t2p_l8060_7747c679ad_13, local_t2p_l8061_704f8762e1_14, local_t2p_l8062_6831ee8103_15, local_t2p_l8063_6712e6817b_16, local_t2p_l8064_b3746c63d8_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8064_b3746c63d8_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8047_06e5ef0c0f_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l8048_03f529ab2e_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l8049_e5dd5883e7_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l8050_81a0df839e_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l8051_0a4b56c880_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l8052_34b7fbb029_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l8053_899a3befe5_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8054_9a0c3feb05_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8055_b323ae9f46_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8056_69d0a8fc93_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l8057_debb867ce3_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l8058_a9ce544794_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8059_1af47646b7_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8060_7747c679ad_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8061_704f8762e1_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8062_6831ee8103_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8063_6712e6817b_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_29_fd084c1406(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture5.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture6.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture7.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture8.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture9.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture10.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture11.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture12.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture13.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture14.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture15.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture16.get()
                        value_89 = _Cell(value_88)
                        return value_55(value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_29_fd084c1406, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_29_fd084c1406), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_90 = _roots.keep(value_55(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_91)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_308d98c838 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_308d98c838(state, local_t2p_l8180_88f9e7d240_0, local_t2p_l8181_ca775cce7e_1, local_t2p_l8182_7b0bbe03b3_2, local_t2p_l8183_fe8afed57b_3, local_t2p_l8184_485f602eec_4, local_t2p_l8185_e5585c0f4e_5, local_t2p_l8186_70109fc231_6, local_t2p_l8187_625b06f8d2_7, local_t2p_l8188_d12727f7cc_8, local_t2p_l8189_ab41a7b3b7_9, local_t2p_l8190_8298c5001a_10, local_t2p_l8191_97dc9190e5_11, local_t2p_l8192_77a9ed2941_12, local_t2p_l8193_53396318bb_13, local_t2p_l8194_60c22d6665_14, local_t2p_l8195_3ff67a1477_15, local_t2p_l8196_99195b8373_16, local_t2p_l8197_8a9e2738e9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_308d98c838"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_308d98c838, unit_35b2ee1751ba, unit_58ae29564c0d, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_308d98c838:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_308d98c838 = True
    with state._heap.frame(state, (local_t2p_l8180_88f9e7d240_0, local_t2p_l8181_ca775cce7e_1, local_t2p_l8182_7b0bbe03b3_2, local_t2p_l8183_fe8afed57b_3, local_t2p_l8184_485f602eec_4, local_t2p_l8185_e5585c0f4e_5, local_t2p_l8186_70109fc231_6, local_t2p_l8187_625b06f8d2_7, local_t2p_l8188_d12727f7cc_8, local_t2p_l8189_ab41a7b3b7_9, local_t2p_l8190_8298c5001a_10, local_t2p_l8191_97dc9190e5_11, local_t2p_l8192_77a9ed2941_12, local_t2p_l8193_53396318bb_13, local_t2p_l8194_60c22d6665_14, local_t2p_l8195_3ff67a1477_15, local_t2p_l8196_99195b8373_16, local_t2p_l8197_8a9e2738e9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8197_8a9e2738e9_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l8197_8a9e2738e9_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8180_88f9e7d240_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l8181_ca775cce7e_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l8182_7b0bbe03b3_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l8183_fe8afed57b_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l8184_485f602eec_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l8185_e5585c0f4e_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l8186_70109fc231_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l8187_625b06f8d2_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l8188_d12727f7cc_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l8189_ab41a7b3b7_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l8190_8298c5001a_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l8191_97dc9190e5_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l8192_77a9ed2941_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l8193_53396318bb_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l8194_60c22d6665_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l8195_3ff67a1477_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l8196_99195b8373_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_29_66990ff914(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_29_66990ff914, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28824_29_66990ff914), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l8197_8a9e2738e9_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l8180_88f9e7d240_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l8181_ca775cce7e_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l8182_7b0bbe03b3_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l8183_fe8afed57b_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l8184_485f602eec_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l8185_e5585c0f4e_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l8186_70109fc231_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l8187_625b06f8d2_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l8188_d12727f7cc_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l8189_ab41a7b3b7_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l8190_8298c5001a_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l8191_97dc9190e5_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l8192_77a9ed2941_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l8193_53396318bb_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l8194_60c22d6665_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l8195_3ff67a1477_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l8196_99195b8373_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28824_30_f1405e8cb2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28824_30_f1405e8cb2, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_28824_30_f1405e8cb2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_177a6268bf = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_177a6268bf(state, local_t2p_l8290_0888aa4213_0, local_t2p_l8291_450948a8a1_1, local_t2p_l8292_6018701298_2, local_t2p_l8293_aad8ed4621_3, local_t2p_l8294_efbd9854dc_4, local_t2p_l8295_b8e287cf68_5, local_t2p_l8296_22dde725ec_6, local_t2p_l8297_1f2ac160b2_7, local_t2p_l8298_3deb5fa819_8, local_t2p_l8299_56a9932a2b_9, local_t2p_l8300_abd0db6430_10, local_t2p_l8301_1857a8a9d8_11, local_t2p_l8302_a046979d51_12, local_t2p_l8303_cd9c20319f_13, local_t2p_l8304_d892cfca38_14, local_t2p_l8305_48dedec651_15, local_t2p_l8306_74e1a4f7be_16, local_t2p_l8307_f5bd32d237_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_177a6268bf"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_177a6268bf, unit_37e901b13eb8, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_177a6268bf:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_177a6268bf = True
    with state._heap.frame(state, (local_t2p_l8290_0888aa4213_0, local_t2p_l8291_450948a8a1_1, local_t2p_l8292_6018701298_2, local_t2p_l8293_aad8ed4621_3, local_t2p_l8294_efbd9854dc_4, local_t2p_l8295_b8e287cf68_5, local_t2p_l8296_22dde725ec_6, local_t2p_l8297_1f2ac160b2_7, local_t2p_l8298_3deb5fa819_8, local_t2p_l8299_56a9932a2b_9, local_t2p_l8300_abd0db6430_10, local_t2p_l8301_1857a8a9d8_11, local_t2p_l8302_a046979d51_12, local_t2p_l8303_cd9c20319f_13, local_t2p_l8304_d892cfca38_14, local_t2p_l8305_48dedec651_15, local_t2p_l8306_74e1a4f7be_16, local_t2p_l8307_f5bd32d237_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8307_f5bd32d237_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l8307_f5bd32d237_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8290_0888aa4213_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l8291_450948a8a1_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l8292_6018701298_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l8293_aad8ed4621_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l8294_efbd9854dc_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l8295_b8e287cf68_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l8296_22dde725ec_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l8297_1f2ac160b2_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l8298_3deb5fa819_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l8299_56a9932a2b_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l8300_abd0db6430_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l8301_1857a8a9d8_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l8302_a046979d51_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l8303_cd9c20319f_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l8304_d892cfca38_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l8305_48dedec651_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l8306_74e1a4f7be_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_28824_29_3b89d31a7d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l8307_f5bd32d237_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l8290_0888aa4213_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l8291_450948a8a1_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l8292_6018701298_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l8293_aad8ed4621_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l8294_efbd9854dc_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l8295_b8e287cf68_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l8296_22dde725ec_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l8297_1f2ac160b2_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l8298_3deb5fa819_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l8299_56a9932a2b_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l8300_abd0db6430_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l8301_1857a8a9d8_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l8302_a046979d51_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l8303_cd9c20319f_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l8304_d892cfca38_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l8305_48dedec651_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l8306_74e1a4f7be_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28824_29_50d46498fd(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28824_29_50d46498fd, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28824_29_50d46498fd), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_2286197166 = False
def fn_boot_1_script_src_mjs_t2p_async_29246_29_2286197166(state, local_t2p_l8439_4a1ede5e49_0, local_t2p_l8440_867298c0d8_1, local_t2p_l8441_e7b9b3b697_2, local_t2p_l8442_20d3087ff6_3, local_t2p_l8443_f76a35223f_4, local_t2p_l8444_19e0d379b9_5, local_t2p_l8445_2022f20e2d_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29246_29_2286197166"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_2286197166, unit_37e901b13eb8, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_2286197166:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_2286197166 = True
    with state._heap.frame(state, (local_t2p_l8439_4a1ede5e49_0, local_t2p_l8440_867298c0d8_1, local_t2p_l8441_e7b9b3b697_2, local_t2p_l8442_20d3087ff6_3, local_t2p_l8443_f76a35223f_4, local_t2p_l8444_19e0d379b9_5, local_t2p_l8445_2022f20e2d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8445_2022f20e2d_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "not-registered"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_12)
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
                value_14 = local_t2p_l8445_2022f20e2d_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8439_4a1ede5e49_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8440_867298c0d8_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8441_e7b9b3b697_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8442_20d3087ff6_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8443_f76a35223f_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8444_19e0d379b9_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29246_29_4efd85765a(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture5.get()
                        value_41 = _Cell(value_40)
                        return value_28(value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29246_29_4efd85765a, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29246_29_4efd85765a), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_42 = _roots.keep(value_28(value_17, value_19, value_21, value_23, value_25, value_27))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_43)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605 = False
def fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605(state, local_t2p_l8464_9a1400bfe6_0, local_t2p_l8465_9d304a61db_1, local_t2p_l8466_29581f528f_2, local_t2p_l8467_49f9b9d822_3, local_t2p_l8468_efab922d5f_4, local_t2p_l8469_91dca0e2dd_5, local_t2p_l8470_4aee142214_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605, unit_37e901b13eb8, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605 = True
    with state._heap.frame(state, (local_t2p_l8464_9a1400bfe6_0, local_t2p_l8465_9d304a61db_1, local_t2p_l8466_29581f528f_2, local_t2p_l8467_49f9b9d822_3, local_t2p_l8468_efab922d5f_4, local_t2p_l8469_91dca0e2dd_5, local_t2p_l8470_4aee142214_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8470_4aee142214_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "registered"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_12)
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
                value_14 = local_t2p_l8470_4aee142214_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8464_9a1400bfe6_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8465_9d304a61db_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8466_29581f528f_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8467_49f9b9d822_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8468_efab922d5f_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8469_91dca0e2dd_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29246_29_fa9cf2174f(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture5.get()
                        value_41 = _Cell(value_40)
                        return value_28(value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29246_29_fa9cf2174f, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29246_29_fa9cf2174f), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_42 = _roots.keep(value_28(value_17, value_19, value_21, value_23, value_25, value_27))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_43)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_404a004cc8 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_404a004cc8(state, local_t2p_l8823_f0cfc2da65_0, local_t2p_l8824_bb9588b6ae_1, local_t2p_l8825_561c89f153_2, local_t2p_l8826_3536381490_3, local_t2p_l8827_93fc84e4a9_4, local_t2p_l8828_4748688e46_5, local_t2p_l8829_5b4c00d21c_6, local_t2p_l8830_85adc675e0_7, local_t2p_l8831_6fa6073f22_8, local_t2p_l8832_c61c6b0688_9, local_t2p_l8833_49ac3da458_10, local_t2p_l8834_9296554949_11, local_t2p_l8835_9a805c0415_12, local_t2p_l8836_6ceb0b16cc_13, local_t2p_l8837_84132b8ce2_14, local_t2p_l8838_bf5b528187_15, local_t2p_l8839_01bf41a9e1_16, local_t2p_l8840_162e2d16e6_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_404a004cc8"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_404a004cc8, unit_757fa30fdc3a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_404a004cc8:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_404a004cc8 = True
    with state._heap.frame(state, (local_t2p_l8823_f0cfc2da65_0, local_t2p_l8824_bb9588b6ae_1, local_t2p_l8825_561c89f153_2, local_t2p_l8826_3536381490_3, local_t2p_l8827_93fc84e4a9_4, local_t2p_l8828_4748688e46_5, local_t2p_l8829_5b4c00d21c_6, local_t2p_l8830_85adc675e0_7, local_t2p_l8831_6fa6073f22_8, local_t2p_l8832_c61c6b0688_9, local_t2p_l8833_49ac3da458_10, local_t2p_l8834_9296554949_11, local_t2p_l8835_9a805c0415_12, local_t2p_l8836_6ceb0b16cc_13, local_t2p_l8837_84132b8ce2_14, local_t2p_l8838_bf5b528187_15, local_t2p_l8839_01bf41a9e1_16, local_t2p_l8840_162e2d16e6_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8840_162e2d16e6_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l8840_162e2d16e6_17.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("loadCache")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l8841_d2b3b538ec_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l8841_d2b3b538ec_26)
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
                                value_28 = local_t2p_l8841_d2b3b538ec_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "has"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l8842_53b060dcd6_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l8842_53b060dcd6_33)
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
                                value_35 = local_t2p_l8841_d2b3b538ec_26
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l8842_53b060dcd6_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l8843_7d8bd9af51_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l8843_7d8bd9af51_39)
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
                            value_41 = local_t2p_l8843_7d8bd9af51_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l8841_d2b3b538ec_26
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l8842_53b060dcd6_33
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l8840_162e2d16e6_17.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("id_28848")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _roots.keep(_Vector([value_51], 1))
                                    local_t2p_l8844_82d88812f5_52 = _roots.bind(_Cell(value_52))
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
                                value_54 = _roots.keep(local_t2p_l8844_82d88812f5_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                        local_t2p_l8845_56adaeb0af_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l8845_56adaeb0af_58)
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
                    value_60 = local_t2p_l8845_56adaeb0af_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                    if value_62:
                        value_64 = local_t2p_l8845_56adaeb0af_58
                        value_63 = value_64
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l8840_162e2d16e6_17.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell("factories")
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l8846_8a3573c1ea_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l8846_8a3573c1ea_70)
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
                                value_72 = local_t2p_l8846_8a3573c1ea_70
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = "has"
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_73, value_76)
                                _stmt_stack[-1].append(value_77)
                                local_t2p_l8847_579a1412e9_77 = value_77
                                _roots.scopes[-1].append(local_t2p_l8847_579a1412e9_77)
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
                                value_79 = local_t2p_l8846_8a3573c1ea_70
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l8847_579a1412e9_77
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_80, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l8848_944070670e_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l8848_944070670e_83)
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
                            value_85 = local_t2p_l8848_944070670e_83
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l8846_8a3573c1ea_70
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l8847_579a1412e9_77
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l8840_162e2d16e6_17.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("id_28848")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_92, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _roots.keep(_Vector([value_95], 1))
                                    local_t2p_l8849_bcb9e690c1_96 = _roots.bind(_Cell(value_96))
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
                                value_98 = _roots.keep(local_t2p_l8849_bcb9e690c1_96)
                                value_99 = value_98
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_86, value_88, value_90, value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = value_101
                        value_63 = value_102
                    value_103 = _roots.keep(value_63)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_104)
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
                value_106 = local_t2p_l8840_162e2d16e6_17.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l8823_f0cfc2da65_0.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l8824_bb9588b6ae_1.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l8825_561c89f153_2.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l8826_3536381490_3.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l8827_93fc84e4a9_4.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l8828_4748688e46_5.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l8829_5b4c00d21c_6.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l8830_85adc675e0_7.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l8831_6fa6073f22_8.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l8832_c61c6b0688_9.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l8833_49ac3da458_10.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l8834_9296554949_11.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l8835_9a805c0415_12.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l8836_6ceb0b16cc_13.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l8837_84132b8ce2_14.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l8838_bf5b528187_15.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = local_t2p_l8839_01bf41a9e1_16.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                def value_142(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_28824_29_8e8e0a6c62(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_143 = capture0.get()
                        value_144 = _Cell(value_143)
                        value_145 = capture1.get()
                        value_146 = _Cell(value_145)
                        value_147 = capture2.get()
                        value_148 = _Cell(value_147)
                        value_149 = capture3.get()
                        value_150 = _Cell(value_149)
                        value_151 = capture4.get()
                        value_152 = _Cell(value_151)
                        value_153 = capture5.get()
                        value_154 = _Cell(value_153)
                        value_155 = capture6.get()
                        value_156 = _Cell(value_155)
                        value_157 = capture7.get()
                        value_158 = _Cell(value_157)
                        value_159 = capture8.get()
                        value_160 = _Cell(value_159)
                        value_161 = capture9.get()
                        value_162 = _Cell(value_161)
                        value_163 = capture10.get()
                        value_164 = _Cell(value_163)
                        value_165 = capture11.get()
                        value_166 = _Cell(value_165)
                        value_167 = capture12.get()
                        value_168 = _Cell(value_167)
                        value_169 = capture13.get()
                        value_170 = _Cell(value_169)
                        value_171 = capture14.get()
                        value_172 = _Cell(value_171)
                        value_173 = capture15.get()
                        value_174 = _Cell(value_173)
                        value_175 = capture16.get()
                        value_176 = _Cell(value_175)
                        return value_142(value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168, value_170, value_172, value_174, value_176)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_28824_29_8e8e0a6c62, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_28824_29_8e8e0a6c62), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_177 = _roots.keep(value_142(value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141))
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_107, value_178)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_23334fe29e = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_23334fe29e(state, local_t2p_l9399_b0c0ad2c9e_0, local_t2p_l9400_17ee4cb310_1, local_t2p_l9401_495499a7ae_2, local_t2p_l9402_7dd4111d32_3, local_t2p_l9403_75bec1ea8e_4, local_t2p_l9404_140a247c70_5, local_t2p_l9405_685b08c1c2_6, local_t2p_l9406_aead88fbae_7, local_t2p_l9407_5f2d5ed123_8, local_t2p_l9408_1b670c07f0_9, local_t2p_l9409_d4468dd993_10, local_t2p_l9410_78e305c09a_11, local_t2p_l9411_80f2f18e2a_12, local_t2p_l9412_f7349bcca8_13, local_t2p_l9413_2fc981e722_14, local_t2p_l9414_b877f34392_15, local_t2p_l9415_941cea1292_16, local_t2p_l9416_a0f3d36e7f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_23334fe29e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_23334fe29e, unit_06e791b0c2d8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_23334fe29e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_23334fe29e = True
    with state._heap.frame(state, (local_t2p_l9399_b0c0ad2c9e_0, local_t2p_l9400_17ee4cb310_1, local_t2p_l9401_495499a7ae_2, local_t2p_l9402_7dd4111d32_3, local_t2p_l9403_75bec1ea8e_4, local_t2p_l9404_140a247c70_5, local_t2p_l9405_685b08c1c2_6, local_t2p_l9406_aead88fbae_7, local_t2p_l9407_5f2d5ed123_8, local_t2p_l9408_1b670c07f0_9, local_t2p_l9409_d4468dd993_10, local_t2p_l9410_78e305c09a_11, local_t2p_l9411_80f2f18e2a_12, local_t2p_l9412_f7349bcca8_13, local_t2p_l9413_2fc981e722_14, local_t2p_l9414_b877f34392_15, local_t2p_l9415_941cea1292_16, local_t2p_l9416_a0f3d36e7f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9416_a0f3d36e7f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9416_a0f3d36e7f_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l9399_b0c0ad2c9e_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9400_17ee4cb310_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9401_495499a7ae_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9402_7dd4111d32_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9403_75bec1ea8e_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9404_140a247c70_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9405_685b08c1c2_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9406_aead88fbae_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9407_5f2d5ed123_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9408_1b670c07f0_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9409_d4468dd993_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9410_78e305c09a_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9411_80f2f18e2a_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9412_f7349bcca8_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9413_2fc981e722_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9414_b877f34392_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9415_941cea1292_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_30372_30_218a840f31(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_30372_30_218a840f31, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_30372_30_218a840f31), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_7f7e8d747f = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_7f7e8d747f(state, local_t2p_l9623_79b62870fb_0, local_t2p_l9624_9d201b5a8d_1, local_t2p_l9625_748040d0b9_2, local_t2p_l9626_bee3119224_3, local_t2p_l9627_2aa0577c4e_4, local_t2p_l9628_3dd930438a_5, local_t2p_l9629_1bbfb3f060_6, local_t2p_l9630_ac9e543b57_7, local_t2p_l9631_d7c5533369_8, local_t2p_l9632_023c3fc4eb_9, local_t2p_l9633_fdd54e6d53_10, local_t2p_l9634_44db9991a8_11, local_t2p_l9635_bd104ead70_12, local_t2p_l9636_1e30f60dc4_13, local_t2p_l9637_88d43a482c_14, local_t2p_l9638_266b00fd9c_15, local_t2p_l9639_1bb1ba498a_16, local_t2p_l9640_04cbc1d247_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_7f7e8d747f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_7f7e8d747f, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_7f7e8d747f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_7f7e8d747f = True
    with state._heap.frame(state, (local_t2p_l9623_79b62870fb_0, local_t2p_l9624_9d201b5a8d_1, local_t2p_l9625_748040d0b9_2, local_t2p_l9626_bee3119224_3, local_t2p_l9627_2aa0577c4e_4, local_t2p_l9628_3dd930438a_5, local_t2p_l9629_1bbfb3f060_6, local_t2p_l9630_ac9e543b57_7, local_t2p_l9631_d7c5533369_8, local_t2p_l9632_023c3fc4eb_9, local_t2p_l9633_fdd54e6d53_10, local_t2p_l9634_44db9991a8_11, local_t2p_l9635_bd104ead70_12, local_t2p_l9636_1e30f60dc4_13, local_t2p_l9637_88d43a482c_14, local_t2p_l9638_266b00fd9c_15, local_t2p_l9639_1bb1ba498a_16, local_t2p_l9640_04cbc1d247_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9640_04cbc1d247_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("id_30751")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("id")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, value_21, value_22, value_23)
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
                value_25 = local_t2p_l9640_04cbc1d247_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("dependency_30874")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("dependency")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, value_27, value_28, value_29)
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
                value_31 = local_t2p_l9640_04cbc1d247_17.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9623_79b62870fb_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9624_9d201b5a8d_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9625_748040d0b9_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9626_bee3119224_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9627_2aa0577c4e_4.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9628_3dd930438a_5.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9629_1bbfb3f060_6.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9630_ac9e543b57_7.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9631_d7c5533369_8.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9632_023c3fc4eb_9.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9633_fdd54e6d53_10.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9634_44db9991a8_11.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9635_bd104ead70_12.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9636_1e30f60dc4_13.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9637_88d43a482c_14.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l9638_266b00fd9c_15.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l9639_1bb1ba498a_16.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30372_30_1e5db20961(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture2.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture3.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture4.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture5.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture6.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture7.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture8.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture9.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture10.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture11.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture12.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture13.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture14.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture15.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture16.get()
                        value_101 = _Cell(value_100)
                        return value_67(value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30372_30_1e5db20961, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30372_30_1e5db20961), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_102 = _roots.keep(value_67(value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_103)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_4d57848700 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_4d57848700(state, local_t2p_l9912_e447c61a3a_0, local_t2p_l9913_31ab5b9167_1, local_t2p_l9914_3eea7f97fd_2, local_t2p_l9915_70e011af05_3, local_t2p_l9916_1925f2ffe2_4, local_t2p_l9917_f2bfdec191_5, local_t2p_l9918_3b8488f2ac_6, local_t2p_l9919_47b5ae2679_7, local_t2p_l9920_73cd8338e8_8, local_t2p_l9921_42100aecd1_9, local_t2p_l9922_655ca60666_10, local_t2p_l9923_2fd1e881f9_11, local_t2p_l9924_88fe22a87d_12, local_t2p_l9925_36bb409012_13, local_t2p_l9926_c5af072ca8_14, local_t2p_l9927_f5be64b9cd_15, local_t2p_l9928_b946622776_16, local_t2p_l9929_bed101c3a7_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_4d57848700"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_4d57848700, unit_757fa30fdc3a, unit_978244ecfe9e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_4d57848700:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_4d57848700 = True
    with state._heap.frame(state, (local_t2p_l9912_e447c61a3a_0, local_t2p_l9913_31ab5b9167_1, local_t2p_l9914_3eea7f97fd_2, local_t2p_l9915_70e011af05_3, local_t2p_l9916_1925f2ffe2_4, local_t2p_l9917_f2bfdec191_5, local_t2p_l9918_3b8488f2ac_6, local_t2p_l9919_47b5ae2679_7, local_t2p_l9920_73cd8338e8_8, local_t2p_l9921_42100aecd1_9, local_t2p_l9922_655ca60666_10, local_t2p_l9923_2fd1e881f9_11, local_t2p_l9924_88fe22a87d_12, local_t2p_l9925_36bb409012_13, local_t2p_l9926_c5af072ca8_14, local_t2p_l9927_f5be64b9cd_15, local_t2p_l9928_b946622776_16, local_t2p_l9929_bed101c3a7_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9929_bed101c3a7_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l9929_bed101c3a7_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l9912_e447c61a3a_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l9913_31ab5b9167_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l9914_3eea7f97fd_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l9915_70e011af05_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l9916_1925f2ffe2_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l9917_f2bfdec191_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l9918_3b8488f2ac_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l9919_47b5ae2679_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l9920_73cd8338e8_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l9921_42100aecd1_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l9922_655ca60666_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l9923_2fd1e881f9_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l9924_88fe22a87d_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l9925_36bb409012_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l9926_c5af072ca8_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l9927_f5be64b9cd_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l9928_b946622776_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_30372_30_b08056dfa2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_30372_30_b08056dfa2, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_30372_30_b08056dfa2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l9929_bed101c3a7_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l9912_e447c61a3a_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l9913_31ab5b9167_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l9914_3eea7f97fd_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l9915_70e011af05_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l9916_1925f2ffe2_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l9917_f2bfdec191_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l9918_3b8488f2ac_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l9919_47b5ae2679_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l9920_73cd8338e8_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l9921_42100aecd1_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l9922_655ca60666_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l9923_2fd1e881f9_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l9924_88fe22a87d_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l9925_36bb409012_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l9926_c5af072ca8_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l9927_f5be64b9cd_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l9928_b946622776_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30372_30_d845fd8fb1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30372_30_d845fd8fb1, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30372_30_d845fd8fb1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9(state, local_t2p_l10079_98cf69adfd_0, local_t2p_l10080_b5911d4d76_1, local_t2p_l10081_82ea94d80c_2, local_t2p_l10082_6d71e667fb_3, local_t2p_l10083_3312007f5f_4, local_t2p_l10084_379666f2b0_5, local_t2p_l10085_ce39502e35_6, local_t2p_l10086_4273bea5c2_7, local_t2p_l10087_af4323712b_8, local_t2p_l10088_f9a1a542e9_9, local_t2p_l10089_ccedb26e1c_10, local_t2p_l10090_e06f33721f_11, local_t2p_l10091_67eeb642ab_12, local_t2p_l10092_5324e1a3cb_13, local_t2p_l10093_8544fa40b6_14, local_t2p_l10094_f018536746_15, local_t2p_l10095_2242e3ee69_16, local_t2p_l10096_4a87bbbf9c_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_3e507fd4f9 = True
    with state._heap.frame(state, (local_t2p_l10079_98cf69adfd_0, local_t2p_l10080_b5911d4d76_1, local_t2p_l10081_82ea94d80c_2, local_t2p_l10082_6d71e667fb_3, local_t2p_l10083_3312007f5f_4, local_t2p_l10084_379666f2b0_5, local_t2p_l10085_ce39502e35_6, local_t2p_l10086_4273bea5c2_7, local_t2p_l10087_af4323712b_8, local_t2p_l10088_f9a1a542e9_9, local_t2p_l10089_ccedb26e1c_10, local_t2p_l10090_e06f33721f_11, local_t2p_l10091_67eeb642ab_12, local_t2p_l10092_5324e1a3cb_13, local_t2p_l10093_8544fa40b6_14, local_t2p_l10094_f018536746_15, local_t2p_l10095_2242e3ee69_16, local_t2p_l10096_4a87bbbf9c_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10096_4a87bbbf9c_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("open_30391")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10096_4a87bbbf9c_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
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
                value_27 = local_t2p_l10096_4a87bbbf9c_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10079_98cf69adfd_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10080_b5911d4d76_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10081_82ea94d80c_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10082_6d71e667fb_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10083_3312007f5f_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10084_379666f2b0_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10085_ce39502e35_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10086_4273bea5c2_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10087_af4323712b_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10088_f9a1a542e9_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10089_ccedb26e1c_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10090_e06f33721f_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10091_67eeb642ab_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10092_5324e1a3cb_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10093_8544fa40b6_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10094_f018536746_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10095_2242e3ee69_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_30372_30_b06f892db6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0 = False
def fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0(state, local_t2p_l10227_f503dc1ac8_0, local_t2p_l10228_f731541311_1, local_t2p_l10229_a2b27d3716_2, local_t2p_l10230_38030acddc_3, local_t2p_l10231_f1c87c9cf6_4, local_t2p_l10232_44577078a5_5, local_t2p_l10233_2df09d1c20_6, local_t2p_l10234_a890d7cf19_7, local_t2p_l10235_5803e3c8f1_8, local_t2p_l10236_7ba2bf5a47_9, local_t2p_l10237_8dea28473d_10, local_t2p_l10238_0c8fe1efc1_11, local_t2p_l10239_dc9333bdd0_12, local_t2p_l10240_857b0cc594_13, local_t2p_l10241_a9533638bf_14, local_t2p_l10242_e8a1ace593_15, local_t2p_l10243_36411e285d_16, local_t2p_l10244_c0144601d2_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0, unit_757fa30fdc3a, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0 = True
    with state._heap.frame(state, (local_t2p_l10227_f503dc1ac8_0, local_t2p_l10228_f731541311_1, local_t2p_l10229_a2b27d3716_2, local_t2p_l10230_38030acddc_3, local_t2p_l10231_f1c87c9cf6_4, local_t2p_l10232_44577078a5_5, local_t2p_l10233_2df09d1c20_6, local_t2p_l10234_a890d7cf19_7, local_t2p_l10235_5803e3c8f1_8, local_t2p_l10236_7ba2bf5a47_9, local_t2p_l10237_8dea28473d_10, local_t2p_l10238_0c8fe1efc1_11, local_t2p_l10239_dc9333bdd0_12, local_t2p_l10240_857b0cc594_13, local_t2p_l10241_a9533638bf_14, local_t2p_l10242_e8a1ace593_15, local_t2p_l10243_36411e285d_16, local_t2p_l10244_c0144601d2_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10244_c0144601d2_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10227_f503dc1ac8_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l10228_f731541311_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l10229_a2b27d3716_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10230_38030acddc_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10231_f1c87c9cf6_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10232_44577078a5_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10233_2df09d1c20_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10234_a890d7cf19_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10235_5803e3c8f1_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10236_7ba2bf5a47_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10237_8dea28473d_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10238_0c8fe1efc1_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10239_dc9333bdd0_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10240_857b0cc594_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10241_a9533638bf_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10242_e8a1ace593_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10243_36411e285d_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_31207_31_333a37c698(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture5.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture6.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture7.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture8.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture9.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture10.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture11.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture12.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture13.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture14.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture15.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture16.get()
                        value_89 = _Cell(value_88)
                        return value_55(value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_31207_31_333a37c698, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_31207_31_333a37c698), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_90 = _roots.keep(value_55(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(0.0)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_20, value_91, value_92)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_b84b7b0c8a = False
def fn_boot_1_script_src_mjs_t2p_async_31207_31_b84b7b0c8a(state, local_t2p_l10320_723a821aff_0, local_t2p_l10321_34d233b779_1, local_t2p_l10322_c5470bf3cb_2, local_t2p_l10323_b190c2aa4a_3, local_t2p_l10324_66df733f87_4, local_t2p_l10325_c8d82e2917_5, local_t2p_l10326_88cc9910df_6, local_t2p_l10327_34f577bd1e_7, local_t2p_l10328_7a0913c5f2_8, local_t2p_l10329_15c42c5ef7_9, local_t2p_l10330_109bf4a32f_10, local_t2p_l10331_74767459bd_11, local_t2p_l10332_9da63603bf_12, local_t2p_l10333_4d0ef49727_13, local_t2p_l10334_c99d2857a2_14, local_t2p_l10335_2818e3be8e_15, local_t2p_l10336_268df3c2cc_16, local_t2p_l10337_0879cbe4af_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31207_31_b84b7b0c8a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_b84b7b0c8a, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_b84b7b0c8a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_b84b7b0c8a = True
    with state._heap.frame(state, (local_t2p_l10320_723a821aff_0, local_t2p_l10321_34d233b779_1, local_t2p_l10322_c5470bf3cb_2, local_t2p_l10323_b190c2aa4a_3, local_t2p_l10324_66df733f87_4, local_t2p_l10325_c8d82e2917_5, local_t2p_l10326_88cc9910df_6, local_t2p_l10327_34f577bd1e_7, local_t2p_l10328_7a0913c5f2_8, local_t2p_l10329_15c42c5ef7_9, local_t2p_l10330_109bf4a32f_10, local_t2p_l10331_74767459bd_11, local_t2p_l10332_9da63603bf_12, local_t2p_l10333_4d0ef49727_13, local_t2p_l10334_c99d2857a2_14, local_t2p_l10335_2818e3be8e_15, local_t2p_l10336_268df3c2cc_16, local_t2p_l10337_0879cbe4af_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10337_0879cbe4af_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("error_31321")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("error")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, value_21, value_22, value_23)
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
                value_25 = local_t2p_l10337_0879cbe4af_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10320_723a821aff_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10321_34d233b779_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10322_c5470bf3cb_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10323_b190c2aa4a_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10324_66df733f87_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10325_c8d82e2917_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10326_88cc9910df_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10327_34f577bd1e_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10328_7a0913c5f2_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10329_15c42c5ef7_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10330_109bf4a32f_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10331_74767459bd_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10332_9da63603bf_12.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10333_4d0ef49727_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10334_c99d2857a2_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10335_2818e3be8e_15.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10336_268df3c2cc_16.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_31207_31_015c33ee79(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture6.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture7.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture8.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture9.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture10.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture11.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture12.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture13.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture14.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture15.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture16.get()
                        value_95 = _Cell(value_94)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_31207_31_015c33ee79, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_31207_31_015c33ee79), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_96 = _roots.keep(value_61(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_97)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_df8d4547b3 = False
def fn_boot_1_script_src_mjs_t2p_async_33147_33_df8d4547b3(state, local_t2p_l10949_1ba10183fb_0, local_t2p_l10950_a73436e632_1, local_t2p_l10951_0f211192c0_2, local_t2p_l10952_264136c136_3, local_t2p_l10953_f482536d1f_4, local_t2p_l10954_9f4a77600a_5, local_t2p_l10955_dc4396b00f_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33147_33_df8d4547b3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_df8d4547b3, unit_72981a21d3ff, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_df8d4547b3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_df8d4547b3 = True
    with state._heap.frame(state, (local_t2p_l10949_1ba10183fb_0, local_t2p_l10950_a73436e632_1, local_t2p_l10951_0f211192c0_2, local_t2p_l10952_264136c136_3, local_t2p_l10953_f482536d1f_4, local_t2p_l10954_9f4a77600a_5, local_t2p_l10955_dc4396b00f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10955_dc4396b00f_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10955_dc4396b00f_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("exports_33202")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_14)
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
                value_16 = local_t2p_l10955_dc4396b00f_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10949_1ba10183fb_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10950_a73436e632_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10951_0f211192c0_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10952_264136c136_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10953_f482536d1f_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10954_9f4a77600a_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_33147_33_15e8cecc93(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture3.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture4.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture5.get()
                        value_44 = _Cell(value_43)
                        return value_30(value_33, value_35, value_37, value_40, value_42, value_44)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_33147_33_15e8cecc93, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_33147_33_15e8cecc93), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_45 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_46)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_ac95c97ecc = False
def fn_boot_1_script_src_mjs_t2p_async_33147_33_ac95c97ecc(state, local_t2p_l10964_573bc28662_0, local_t2p_l10965_8221dadab7_1, local_t2p_l10966_df2a2d54e1_2, local_t2p_l10967_477632d4fe_3, local_t2p_l10968_6a74e495af_4, local_t2p_l10969_f927b9b55b_5, local_t2p_l10970_1990701354_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33147_33_ac95c97ecc"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_ac95c97ecc, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_ac95c97ecc:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_ac95c97ecc = True
    with state._heap.frame(state, (local_t2p_l10964_573bc28662_0, local_t2p_l10965_8221dadab7_1, local_t2p_l10966_df2a2d54e1_2, local_t2p_l10967_477632d4fe_3, local_t2p_l10968_6a74e495af_4, local_t2p_l10969_f927b9b55b_5, local_t2p_l10970_1990701354_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10970_1990701354_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("exports_33202")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10970_1990701354_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_9, value_10, value_14)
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
                value_16 = local_t2p_l10970_1990701354_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10964_573bc28662_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10965_8221dadab7_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10966_df2a2d54e1_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l10967_477632d4fe_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l10968_6a74e495af_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10969_f927b9b55b_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33147_33_e46aa1341d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture3.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture4.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture5.get()
                        value_44 = _Cell(value_43)
                        return value_30(value_33, value_35, value_37, value_40, value_42, value_44)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33147_33_e46aa1341d, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33147_33_e46aa1341d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_45 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_46)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b = False
def fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b(state, local_t2p_l11202_48c47e5f42_0, local_t2p_l11203_23e4de2771_1, local_t2p_l11204_0d91fe6ef1_2, local_t2p_l11205_852a4a36bf_3, local_t2p_l11206_93a62e0da7_4, local_t2p_l11207_ab4b4ee46d_5, local_t2p_l11208_62878ba059_6, local_t2p_l11209_5a2767cf72_7, local_t2p_l11210_cb5cbab717_8, local_t2p_l11211_feb802345f_9, local_t2p_l11212_b428d23540_10, local_t2p_l11213_3f31f6a5f1_11, local_t2p_l11214_5784cbc91a_12, local_t2p_l11215_59f1656657_13, local_t2p_l11216_c4037145b8_14, local_t2p_l11217_14ad428a93_15, local_t2p_l11218_b27c850fe6_16, local_t2p_l11219_b9f907e43d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b, unit_4546ae49b926, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b = True
    with state._heap.frame(state, (local_t2p_l11202_48c47e5f42_0, local_t2p_l11203_23e4de2771_1, local_t2p_l11204_0d91fe6ef1_2, local_t2p_l11205_852a4a36bf_3, local_t2p_l11206_93a62e0da7_4, local_t2p_l11207_ab4b4ee46d_5, local_t2p_l11208_62878ba059_6, local_t2p_l11209_5a2767cf72_7, local_t2p_l11210_cb5cbab717_8, local_t2p_l11211_feb802345f_9, local_t2p_l11212_b428d23540_10, local_t2p_l11213_3f31f6a5f1_11, local_t2p_l11214_5784cbc91a_12, local_t2p_l11215_59f1656657_13, local_t2p_l11216_c4037145b8_14, local_t2p_l11217_14ad428a93_15, local_t2p_l11218_b27c850fe6_16, local_t2p_l11219_b9f907e43d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11219_b9f907e43d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l11219_b9f907e43d_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l11220_f150840550_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l11220_f150840550_23)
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
                        value_25 = local_t2p_l11220_f150840550_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "importChunk"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l11221_a35301c566_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l11221_a35301c566_30)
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
                        value_32 = local_t2p_l11220_f150840550_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l11221_a35301c566_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l11222_f317f1cb62_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l11222_f317f1cb62_36)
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
                    value_38 = local_t2p_l11222_f317f1cb62_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l11220_f150840550_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l11221_a35301c566_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l11219_b9f907e43d_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("ownerId_33626")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l11219_b9f907e43d_17.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("fileName_33634")
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l11219_b9f907e43d_17.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("preload_33643")
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _roots.keep(_Vector([value_48, value_53, value_58], 3))
                            local_t2p_l11223_e0c947f1b8_59 = _roots.bind(_Cell(value_59))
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
                        value_61 = _roots.keep(local_t2p_l11223_e0c947f1b8_59)
                        value_62 = value_61
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = value_64
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_66)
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
                value_68 = local_t2p_l11219_b9f907e43d_17.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l11202_48c47e5f42_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l11203_23e4de2771_1.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l11204_0d91fe6ef1_2.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l11205_852a4a36bf_3.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l11206_93a62e0da7_4.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l11207_ab4b4ee46d_5.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l11208_62878ba059_6.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l11209_5a2767cf72_7.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l11210_cb5cbab717_8.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l11211_feb802345f_9.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l11212_b428d23540_10.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l11213_3f31f6a5f1_11.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l11214_5784cbc91a_12.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l11215_59f1656657_13.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l11216_c4037145b8_14.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l11217_14ad428a93_15.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l11218_b27c850fe6_16.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                def value_104(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_33614_34_f5ea870bfe(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_105 = capture0.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture1.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture2.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture3.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture4.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture5.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture6.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture7.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture8.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture9.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture10.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture11.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture12.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture13.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture14.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture15.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture16.get()
                        value_138 = _Cell(value_137)
                        return value_104(value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130, value_132, value_134, value_136, value_138)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_33614_34_f5ea870bfe, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_33614_34_f5ea870bfe), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_139 = _roots.keep(value_104(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103))
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_140)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725 = False
def fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725(state, local_t2p_l11977_4f72c246d4_0, local_t2p_l11978_b41a500eb2_1, local_t2p_l11979_a1d52fb37b_2, local_t2p_l11980_3cd9fd8028_3, local_t2p_l11981_9f2023f6c3_4, local_t2p_l11982_77dad18a91_5, local_t2p_l11983_2e298fb5b6_6, local_t2p_l11984_4d5f05fa66_7, local_t2p_l11985_369e22cd37_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725 = True
    with state._heap.frame(state, (local_t2p_l11977_4f72c246d4_0, local_t2p_l11978_b41a500eb2_1, local_t2p_l11979_a1d52fb37b_2, local_t2p_l11980_3cd9fd8028_3, local_t2p_l11981_9f2023f6c3_4, local_t2p_l11982_77dad18a91_5, local_t2p_l11983_2e298fb5b6_6, local_t2p_l11984_4d5f05fa66_7, local_t2p_l11985_369e22cd37_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l11985_369e22cd37_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("error_35124")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("error")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_11, value_12, value_13, value_14)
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
                value_16 = local_t2p_l11985_369e22cd37_8.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11977_4f72c246d4_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11978_b41a500eb2_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11979_a1d52fb37b_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11980_3cd9fd8028_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l11981_9f2023f6c3_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l11982_77dad18a91_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l11983_2e298fb5b6_6.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l11984_4d5f05fa66_7.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35033_35_b625163e29(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture3.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture4.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture5.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture6.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture7.get()
                        value_51 = _Cell(value_50)
                        return value_34(value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35033_35_b625163e29, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35033_35_b625163e29), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_52 = _roots.keep(value_34(value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_53)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87 = False
def fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87(state, local_t2p_l12008_e0b74f9a61_0, local_t2p_l12009_ef2176f9bf_1, local_t2p_l12010_201c8d08e1_2, local_t2p_l12011_a4d3669277_3, local_t2p_l12012_804da91e3c_4, local_t2p_l12013_3e54f0f6cc_5, local_t2p_l12014_d5ce979cf8_6, local_t2p_l12015_892033a4ac_7, local_t2p_l12016_42f06e394f_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87 = True
    with state._heap.frame(state, (local_t2p_l12008_e0b74f9a61_0, local_t2p_l12009_ef2176f9bf_1, local_t2p_l12010_201c8d08e1_2, local_t2p_l12011_a4d3669277_3, local_t2p_l12012_804da91e3c_4, local_t2p_l12013_3e54f0f6cc_5, local_t2p_l12014_d5ce979cf8_6, local_t2p_l12015_892033a4ac_7, local_t2p_l12016_42f06e394f_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l12016_42f06e394f_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l12008_e0b74f9a61_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l12009_ef2176f9bf_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l12010_201c8d08e1_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l12011_a4d3669277_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l12012_804da91e3c_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12013_3e54f0f6cc_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l12014_d5ce979cf8_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l12015_892033a4ac_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_35033_35_5b3dc62c35(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture5.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture6.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture7.get()
                        value_45 = _Cell(value_44)
                        return value_28(value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_35033_35_5b3dc62c35, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_35033_35_5b3dc62c35), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_46 = _roots.keep(value_28(value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_47)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b = False
def fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b(state, local_t2p_l12017_25d0ca82fe_0, local_t2p_l12018_993d675970_1, local_t2p_l12019_7cd9dceecd_2, local_t2p_l12020_2b27137d5c_3, local_t2p_l12021_e17bb32bd3_4, local_t2p_l12022_ecc657a705_5, local_t2p_l12023_e8ca29bb38_6, local_t2p_l12024_b94bc71107_7, local_t2p_l12025_6a07e2649a_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35033_35_e28b8f9c2b = True
    with state._heap.frame(state, (local_t2p_l12017_25d0ca82fe_0, local_t2p_l12018_993d675970_1, local_t2p_l12019_7cd9dceecd_2, local_t2p_l12020_2b27137d5c_3, local_t2p_l12021_e17bb32bd3_4, local_t2p_l12022_ecc657a705_5, local_t2p_l12023_e8ca29bb38_6, local_t2p_l12024_b94bc71107_7, local_t2p_l12025_6a07e2649a_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l12025_6a07e2649a_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l12017_25d0ca82fe_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l12018_993d675970_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l12019_7cd9dceecd_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l12020_2b27137d5c_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l12021_e17bb32bd3_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12022_ecc657a705_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l12023_e8ca29bb38_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l12024_b94bc71107_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture5.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture6.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture7.get()
                        value_45 = _Cell(value_44)
                        return value_28(value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_35033_35_f962be9725), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_46 = _roots.keep(value_28(value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_11, value_47)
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
                value_49 = local_t2p_l12025_6a07e2649a_8.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12017_25d0ca82fe_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12018_993d675970_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12019_7cd9dceecd_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12020_2b27137d5c_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12021_e17bb32bd3_4.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12022_ecc657a705_5.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l12023_e8ca29bb38_6.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l12024_b94bc71107_7.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture1.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture2.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture3.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture4.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture5.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture6.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture7.get()
                        value_84 = _Cell(value_83)
                        return value_67(value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_35033_35_3a3b9b3c87), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_85 = _roots.keep(value_67(value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_86)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_a0be0b9b5b = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_a0be0b9b5b(state, local_t2p_l12253_06cfaac842_0, local_t2p_l12254_2ad1d37ebb_1, local_t2p_l12255_bdee62e21e_2, local_t2p_l12256_0be7cf6799_3, local_t2p_l12257_5e5db79498_4, local_t2p_l12258_5184e4964d_5, local_t2p_l12259_95c774c17f_6, local_t2p_l12260_26444fa6a8_7, local_t2p_l12261_d40f15b844_8, local_t2p_l12262_c41396b457_9, local_t2p_l12263_f5d23d2a0d_10, local_t2p_l12264_bd6831adcc_11, local_t2p_l12265_d2800c4c07_12, local_t2p_l12266_b9064e2fb7_13, local_t2p_l12267_8beb962b82_14, local_t2p_l12268_98886bf7f6_15, local_t2p_l12269_820b3ca0c6_16, local_t2p_l12270_60b5478b7c_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_a0be0b9b5b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_a0be0b9b5b, unit_4546ae49b926, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_a0be0b9b5b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_a0be0b9b5b = True
    with state._heap.frame(state, (local_t2p_l12253_06cfaac842_0, local_t2p_l12254_2ad1d37ebb_1, local_t2p_l12255_bdee62e21e_2, local_t2p_l12256_0be7cf6799_3, local_t2p_l12257_5e5db79498_4, local_t2p_l12258_5184e4964d_5, local_t2p_l12259_95c774c17f_6, local_t2p_l12260_26444fa6a8_7, local_t2p_l12261_d40f15b844_8, local_t2p_l12262_c41396b457_9, local_t2p_l12263_f5d23d2a0d_10, local_t2p_l12264_bd6831adcc_11, local_t2p_l12265_d2800c4c07_12, local_t2p_l12266_b9064e2fb7_13, local_t2p_l12267_8beb962b82_14, local_t2p_l12268_98886bf7f6_15, local_t2p_l12269_820b3ca0c6_16, local_t2p_l12270_60b5478b7c_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l12270_60b5478b7c_17.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("factories")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l12271_0f9ed6e43e_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l12271_0f9ed6e43e_24)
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
                        value_26 = local_t2p_l12271_0f9ed6e43e_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "delete"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l12272_0b354c2656_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l12272_0b354c2656_31)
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
                        value_33 = local_t2p_l12271_0f9ed6e43e_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l12272_0b354c2656_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l12273_8ed19b4dd6_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l12273_8ed19b4dd6_37)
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
                    value_39 = local_t2p_l12273_8ed19b4dd6_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l12271_0f9ed6e43e_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l12272_0b354c2656_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l12270_60b5478b7c_17.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("id_34300")
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_46, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l12274_aa4d68b4a7_50 = _roots.bind(_Cell(value_50))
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
                        value_52 = _roots.keep(local_t2p_l12274_aa4d68b4a7_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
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
                value_57 = local_t2p_l12270_60b5478b7c_17.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12253_06cfaac842_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12254_2ad1d37ebb_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l12255_bdee62e21e_2.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l12256_0be7cf6799_3.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l12257_5e5db79498_4.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l12258_5184e4964d_5.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l12259_95c774c17f_6.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l12260_26444fa6a8_7.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l12261_d40f15b844_8.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l12262_c41396b457_9.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l12263_f5d23d2a0d_10.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l12264_bd6831adcc_11.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l12265_d2800c4c07_12.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l12266_b9064e2fb7_13.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l12267_8beb962b82_14.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l12268_98886bf7f6_15.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l12269_820b3ca0c6_16.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                def value_93(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_34191_34_d5291e7a94(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_94 = capture0.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture1.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture2.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture3.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture4.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture5.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture6.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture7.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture8.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture9.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture10.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture11.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture12.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture13.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture14.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture15.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture16.get()
                        value_127 = _Cell(value_126)
                        return value_93(value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_34191_34_d5291e7a94, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_34191_34_d5291e7a94), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_128 = _roots.keep(value_93(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92))
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_58, value_129)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_b592977114 = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_b592977114(state, local_t2p_l12392_ececb66e17_0, local_t2p_l12393_3707b5c31d_1, local_t2p_l12394_6e838bdb6e_2, local_t2p_l12395_ae05c85e50_3, local_t2p_l12396_8bf0492c21_4, local_t2p_l12397_dddecc6761_5, local_t2p_l12398_1100dfc282_6, local_t2p_l12399_c1204286bc_7, local_t2p_l12400_a630ff910c_8, local_t2p_l12401_fb116b91b3_9, local_t2p_l12402_e006eaf53e_10, local_t2p_l12403_4d748f3014_11, local_t2p_l12404_315e5d4613_12, local_t2p_l12405_c7887ee42e_13, local_t2p_l12406_459a627005_14, local_t2p_l12407_441111b63e_15, local_t2p_l12408_589e150f63_16, local_t2p_l12409_fc8541d53a_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_b592977114"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_b592977114, unit_232313f05355, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_b592977114:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_b592977114 = True
    with state._heap.frame(state, (local_t2p_l12392_ececb66e17_0, local_t2p_l12393_3707b5c31d_1, local_t2p_l12394_6e838bdb6e_2, local_t2p_l12395_ae05c85e50_3, local_t2p_l12396_8bf0492c21_4, local_t2p_l12397_dddecc6761_5, local_t2p_l12398_1100dfc282_6, local_t2p_l12399_c1204286bc_7, local_t2p_l12400_a630ff910c_8, local_t2p_l12401_fb116b91b3_9, local_t2p_l12402_e006eaf53e_10, local_t2p_l12403_4d748f3014_11, local_t2p_l12404_315e5d4613_12, local_t2p_l12405_c7887ee42e_13, local_t2p_l12406_459a627005_14, local_t2p_l12407_441111b63e_15, local_t2p_l12408_589e150f63_16, local_t2p_l12409_fc8541d53a_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_19 = local_t2p_l12409_fc8541d53a_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12408_589e150f63_16.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l12409_fc8541d53a_17.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("row_34396")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l12409_fc8541d53a_17.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("fileName_34211")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_37():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_38 = local_t2p_l12409_fc8541d53a_17.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = _Cell(value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = _Cell("factories")
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    local_t2p_l12410_b555d1f0a6_43 = value_43
                                                    _roots.scopes[-1].append(local_t2p_l12410_b555d1f0a6_43)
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
                                                    value_45 = local_t2p_l12410_b555d1f0a6_43
                                                    value_46 = _Cell(value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = "get"
                                                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    local_t2p_l12411_374d14f51d_50 = value_50
                                                    _roots.scopes[-1].append(local_t2p_l12411_374d14f51d_50)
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
                                                    value_52 = local_t2p_l12410_b555d1f0a6_43
                                                    value_53 = _Cell(value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = local_t2p_l12411_374d14f51d_50
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    local_t2p_l12412_ec7f0635a3_56 = value_56
                                                    _roots.scopes[-1].append(local_t2p_l12412_ec7f0635a3_56)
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
                                                value_58 = local_t2p_l12412_ec7f0635a3_56
                                                value_59 = _Cell(value_58)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = local_t2p_l12410_b555d1f0a6_43
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = local_t2p_l12411_374d14f51d_50
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_64 = local_t2p_l12409_fc8541d53a_17.get()
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell("ownerId_34203")
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_65, value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _roots.keep(_Vector([value_68], 1))
                                                        local_t2p_l12413_571c69d5d2_69 = _roots.bind(_Cell(value_69))
                                                    value_71 = _roots.keep(local_t2p_l12413_571c69d5d2_69)
                                                    value_72 = value_71
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_37())
                                        local_t2p_l12414_b7c2755cb9_76 = value_76
                                        _roots.scopes[-1].append(local_t2p_l12414_b7c2755cb9_76)
                                    value_78 = local_t2p_l12414_b7c2755cb9_76
                                    value_79 = value_78.tag
                                    value_80 = value_79 == 0
                                    value_81 = value_80
                                    if not value_80:
                                        value_82 = local_t2p_l12414_b7c2755cb9_76
                                        value_83 = value_82.tag
                                        value_84 = value_83 == 1
                                        value_81 = value_84
                                    if value_81:
                                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_86)
                                        value_85 = value_86
                                    else:
                                        value_87 = local_t2p_l12414_b7c2755cb9_76
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell("rev")
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_85 = value_90
                                    value_91 = _roots.keep(value_85)
                                local_t2p_l12415_752e2bbfd5_91 = _roots.bind(_Cell(value_91))
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_93 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_93:
                                        break
                                    try:
                                        def value_94():
                                            with _roots.heap.statement_context:
                                                value_95 = local_t2p_l12415_752e2bbfd5_91.get()
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = value_95.tag
                                                value_97 = value_96 == 0
                                                value_98 = value_97
                                                if not value_97:
                                                    value_99 = local_t2p_l12415_752e2bbfd5_91.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = value_99.tag
                                                    value_101 = value_100 == 1
                                                    value_98 = value_101
                                                if value_98:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_102 = local_t2p_l12409_fc8541d53a_17.get()
                                                                        _stmt_stack[-1].append(value_102)
                                                                        value_103 = _Cell(value_102)
                                                                        _stmt_stack[-1].append(value_103)
                                                                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_103)
                                                                        _stmt_stack[-1].append(value_104)
                                                                        value_105 = _Cell(value_104)
                                                                        _stmt_stack[-1].append(value_105)
                                                                        value_106 = _Cell("reloadTargets")
                                                                        _stmt_stack[-1].append(value_106)
                                                                        value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_105, value_106)
                                                                        _stmt_stack[-1].append(value_107)
                                                                        local_t2p_l12416_645f05452b_107 = value_107
                                                                        _roots.scopes[-1].append(local_t2p_l12416_645f05452b_107)
                                                                    with _roots.heap.statement_context:
                                                                        value_109 = local_t2p_l12416_645f05452b_107
                                                                        value_110 = _Cell(value_109)
                                                                        _stmt_stack[-1].append(value_110)
                                                                        value_111 = "get"
                                                                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                                                        _stmt_stack[-1].append(value_112)
                                                                        value_113 = _Cell(value_112)
                                                                        _stmt_stack[-1].append(value_113)
                                                                        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_110, value_113)
                                                                        _stmt_stack[-1].append(value_114)
                                                                        local_t2p_l12417_960362e5d1_114 = value_114
                                                                        _roots.scopes[-1].append(local_t2p_l12417_960362e5d1_114)
                                                                    with _roots.heap.statement_context:
                                                                        value_116 = local_t2p_l12416_645f05452b_107
                                                                        value_117 = _Cell(value_116)
                                                                        _stmt_stack[-1].append(value_117)
                                                                        value_118 = local_t2p_l12417_960362e5d1_114
                                                                        value_119 = _Cell(value_118)
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_117, value_119)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        local_t2p_l12418_41fb4cc1d6_120 = value_120
                                                                        _roots.scopes[-1].append(local_t2p_l12418_41fb4cc1d6_120)
                                                                    value_122 = local_t2p_l12418_41fb4cc1d6_120
                                                                    value_123 = _Cell(value_122)
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = local_t2p_l12416_645f05452b_107
                                                                    value_125 = _Cell(value_124)
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = local_t2p_l12417_960362e5d1_114
                                                                    value_127 = _Cell(value_126)
                                                                    _stmt_stack[-1].append(value_127)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_128 = local_t2p_l12409_fc8541d53a_17.get()
                                                                            _stmt_stack[-1].append(value_128)
                                                                            value_129 = _Cell(value_128)
                                                                            _stmt_stack[-1].append(value_129)
                                                                            value_130 = _Cell("ownerId_34203")
                                                                            _stmt_stack[-1].append(value_130)
                                                                            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_129, value_130)
                                                                            _stmt_stack[-1].append(value_131)
                                                                            value_132 = _Cell(value_131)
                                                                            _stmt_stack[-1].append(value_132)
                                                                            value_133 = _roots.keep(_Vector([value_132], 1))
                                                                            local_t2p_l12419_6f4935bf67_133 = _roots.bind(_Cell(value_133))
                                                                        value_135 = _roots.keep(local_t2p_l12419_6f4935bf67_133)
                                                                        value_136 = value_135
                                                                    value_137 = _Cell(value_136)
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_123, value_125, value_127, value_137)
                                                                    _stmt_stack[-1].append(value_138)
                                                                    value_139 = value_138
                                                                local_t2p_l12420_7941e8f99c_139 = value_139
                                                                _roots.scopes[-1].append(local_t2p_l12420_7941e8f99c_139)
                                                            value_141 = local_t2p_l12420_7941e8f99c_139
                                                            value_142 = value_141.tag
                                                            value_143 = value_142 == 0
                                                            value_144 = value_143
                                                            if not value_143:
                                                                value_145 = local_t2p_l12420_7941e8f99c_139
                                                                value_146 = value_145.tag
                                                                value_147 = value_146 == 1
                                                                value_144 = value_147
                                                            if value_144:
                                                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_149)
                                                                value_148 = value_149
                                                            else:
                                                                value_150 = local_t2p_l12420_7941e8f99c_139
                                                                value_151 = _Cell(value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell("rev")
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_151, value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_148 = value_153
                                                            value_154 = _roots.keep(value_148)
                                                        local_t2p_l12415_752e2bbfd5_91.value = value_154
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            with _roots.heap.statement_context:
                                                value_155 = local_t2p_l12415_752e2bbfd5_91.get()
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = value_155.tag
                                                value_157 = value_156 == 0
                                                value_158 = value_157
                                                if not value_157:
                                                    value_159 = local_t2p_l12415_752e2bbfd5_91.get()
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = value_159.tag
                                                    value_161 = value_160 == 1
                                                    value_158 = value_161
                                                if value_158:
                                                    with _roots.heap.statement_context:
                                                        value_162 = local_t2p_l12409_fc8541d53a_17.get()
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = _Cell(value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = _Cell("row_34396")
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_163, value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = _Cell("rev")
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_166, value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        local_t2p_l12415_752e2bbfd5_91.value = value_168
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_94()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        pass
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                            value_169 = local_t2p_l12415_752e2bbfd5_91.get()
                            _stmt_stack[-1].append(value_169)
                            value_170 = value_169
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = _roots.keep(_Vector([value_31, value_36, value_171], 3))
                        local_t2p_l12421_c3fd9c9561_172 = _roots.bind(_Cell(value_172))
                    value_174 = _roots.keep(local_t2p_l12421_c3fd9c9561_172)
                    value_175 = value_174
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("chunkUrl")
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(True)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_176, value_177, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_180)
            _stmt_stack.append([])
            try:
                value_182 = local_t2p_l12409_fc8541d53a_17.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l12392_ececb66e17_0.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = local_t2p_l12393_3707b5c31d_1.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = local_t2p_l12394_6e838bdb6e_2.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = local_t2p_l12395_ae05c85e50_3.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l12396_8bf0492c21_4.get()
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = local_t2p_l12397_dddecc6761_5.get()
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = local_t2p_l12398_1100dfc282_6.get()
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = local_t2p_l12399_c1204286bc_7.get()
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = local_t2p_l12400_a630ff910c_8.get()
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = local_t2p_l12401_fb116b91b3_9.get()
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = local_t2p_l12402_e006eaf53e_10.get()
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = local_t2p_l12403_4d748f3014_11.get()
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = local_t2p_l12404_315e5d4613_12.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l12405_c7887ee42e_13.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = local_t2p_l12406_459a627005_14.get()
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = local_t2p_l12407_441111b63e_15.get()
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = local_t2p_l12408_589e150f63_16.get()
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                def value_218(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_219 = capture0.get()
                        value_220 = _Cell(value_219)
                        value_221 = capture1.get()
                        value_222 = _Cell(value_221)
                        value_223 = capture2.get()
                        value_224 = _Cell(value_223)
                        value_225 = capture3.get()
                        value_226 = _Cell(value_225)
                        value_227 = capture4.get()
                        value_228 = _Cell(value_227)
                        value_229 = capture5.get()
                        value_230 = _Cell(value_229)
                        value_231 = capture6.get()
                        value_232 = _Cell(value_231)
                        value_233 = capture7.get()
                        value_234 = _Cell(value_233)
                        value_235 = capture8.get()
                        value_236 = _Cell(value_235)
                        value_237 = capture9.get()
                        value_238 = _Cell(value_237)
                        value_239 = capture10.get()
                        value_240 = _Cell(value_239)
                        value_241 = capture11.get()
                        value_242 = _Cell(value_241)
                        value_243 = capture12.get()
                        value_244 = _Cell(value_243)
                        value_245 = capture13.get()
                        value_246 = _Cell(value_245)
                        value_247 = capture14.get()
                        value_248 = _Cell(value_247)
                        value_249 = capture15.get()
                        value_250 = _Cell(value_249)
                        value_251 = capture16.get()
                        value_252 = _Cell(value_251)
                        return value_218(value_220, value_222, value_224, value_226, value_228, value_230, value_232, value_234, value_236, value_238, value_240, value_242, value_244, value_246, value_248, value_250, value_252)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_34191_34_2d937349ca), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_253 = _roots.keep(value_218(value_185, value_187, value_189, value_191, value_193, value_195, value_197, value_199, value_201, value_203, value_205, value_207, value_209, value_211, value_213, value_215, value_217))
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_183, value_254)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_6ea41e05ab = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_6ea41e05ab(state, local_t2p_l12786_6c1437ff00_0, local_t2p_l12787_0036bce21a_1, local_t2p_l12788_0d2c35115b_2, local_t2p_l12789_183a032f10_3, local_t2p_l12790_2434d74e13_4, local_t2p_l12791_8a9fbd967a_5, local_t2p_l12792_18ea008b27_6, local_t2p_l12793_b2665e60db_7, local_t2p_l12794_e0bd963da3_8, local_t2p_l12795_5133adfc5a_9, local_t2p_l12796_65227bf82a_10, local_t2p_l12797_4741302780_11, local_t2p_l12798_fb2a900e11_12, local_t2p_l12799_f97e3c1c97_13, local_t2p_l12800_2816a49d2f_14, local_t2p_l12801_e74ca80f72_15, local_t2p_l12802_c90e0cb276_16, local_t2p_l12803_a7d90f4554_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_6ea41e05ab"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_6ea41e05ab, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_6ea41e05ab:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_6ea41e05ab = True
    with state._heap.frame(state, (local_t2p_l12786_6c1437ff00_0, local_t2p_l12787_0036bce21a_1, local_t2p_l12788_0d2c35115b_2, local_t2p_l12789_183a032f10_3, local_t2p_l12790_2434d74e13_4, local_t2p_l12791_8a9fbd967a_5, local_t2p_l12792_18ea008b27_6, local_t2p_l12793_b2665e60db_7, local_t2p_l12794_e0bd963da3_8, local_t2p_l12795_5133adfc5a_9, local_t2p_l12796_65227bf82a_10, local_t2p_l12797_4741302780_11, local_t2p_l12798_fb2a900e11_12, local_t2p_l12799_f97e3c1c97_13, local_t2p_l12800_2816a49d2f_14, local_t2p_l12801_e74ca80f72_15, local_t2p_l12802_c90e0cb276_16, local_t2p_l12803_a7d90f4554_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12803_a7d90f4554_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("visited_34231")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12803_a7d90f4554_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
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
                value_27 = local_t2p_l12803_a7d90f4554_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12786_6c1437ff00_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12787_0036bce21a_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12788_0d2c35115b_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12789_183a032f10_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12790_2434d74e13_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12791_8a9fbd967a_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12792_18ea008b27_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12793_b2665e60db_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12794_e0bd963da3_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12795_5133adfc5a_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12796_65227bf82a_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12797_4741302780_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12798_fb2a900e11_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12799_f97e3c1c97_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12800_2816a49d2f_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12801_e74ca80f72_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12802_c90e0cb276_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34191_34_39bb72552f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34191_34_39bb72552f, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_34191_34_39bb72552f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35293_35_2eba568654 = False
def fn_boot_1_script_src_mjs_t2p_async_35293_35_2eba568654(state, local_t2p_l13087_e46a56337c_0, local_t2p_l13088_2bdd30ce84_1, local_t2p_l13089_488093d23b_2, local_t2p_l13090_8ab35cbb10_3, local_t2p_l13091_73b3c870d1_4, local_t2p_l13092_34ea483e85_5, local_t2p_l13093_ca04ed42ba_6, local_t2p_l13094_a1e2f331a9_7, local_t2p_l13095_d1fec537fd_8, local_t2p_l13096_2f8dd4bc48_9, local_t2p_l13097_f193a8542c_10, local_t2p_l13098_08211d7d0c_11, local_t2p_l13099_907a69b10f_12, local_t2p_l13100_6d44ae87b8_13, local_t2p_l13101_fd51626161_14, local_t2p_l13102_a41b04a963_15, local_t2p_l13103_ef6b1e97f0_16, local_t2p_l13104_18a56980ce_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35293_35_2eba568654"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35293_35_2eba568654, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35293_35_2eba568654:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35293_35_2eba568654 = True
    with state._heap.frame(state, (local_t2p_l13087_e46a56337c_0, local_t2p_l13088_2bdd30ce84_1, local_t2p_l13089_488093d23b_2, local_t2p_l13090_8ab35cbb10_3, local_t2p_l13091_73b3c870d1_4, local_t2p_l13092_34ea483e85_5, local_t2p_l13093_ca04ed42ba_6, local_t2p_l13094_a1e2f331a9_7, local_t2p_l13095_d1fec537fd_8, local_t2p_l13096_2f8dd4bc48_9, local_t2p_l13097_f193a8542c_10, local_t2p_l13098_08211d7d0c_11, local_t2p_l13099_907a69b10f_12, local_t2p_l13100_6d44ae87b8_13, local_t2p_l13101_fd51626161_14, local_t2p_l13102_a41b04a963_15, local_t2p_l13103_ef6b1e97f0_16, local_t2p_l13104_18a56980ce_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13104_18a56980ce_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("generation_35324")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13104_18a56980ce_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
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
                value_27 = local_t2p_l13104_18a56980ce_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13087_e46a56337c_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13088_2bdd30ce84_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13089_488093d23b_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13090_8ab35cbb10_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13091_73b3c870d1_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13092_34ea483e85_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13093_ca04ed42ba_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13094_a1e2f331a9_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13095_d1fec537fd_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13096_2f8dd4bc48_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13097_f193a8542c_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13098_08211d7d0c_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13099_907a69b10f_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13100_6d44ae87b8_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13101_fd51626161_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13102_a41b04a963_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13103_ef6b1e97f0_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35293_35_818c6c08e1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35293_35_818c6c08e1, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35293_35_818c6c08e1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218 = False
def fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218(state, local_t2p_l13558_dc090ac9e0_0, local_t2p_l13559_90d11d18a1_1, local_t2p_l13560_223ef43a1b_2, local_t2p_l13561_04e0b87bb5_3, local_t2p_l13562_7e96d6a2bd_4, local_t2p_l13563_00b3058573_5, local_t2p_l13564_7a37e37bee_6, local_t2p_l13565_2a4cd14791_7, local_t2p_l13566_96d5726b8c_8, local_t2p_l13567_abd2c30302_9, local_t2p_l13568_d321c97f2e_10, local_t2p_l13569_7e5e446306_11, local_t2p_l13570_3d8542ebb7_12, local_t2p_l13571_311e82803f_13, local_t2p_l13572_fd1f73d022_14, local_t2p_l13573_4275fefeee_15, local_t2p_l13574_74a41efe3e_16, local_t2p_l13575_a554352e02_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_7e2a2c5218 = True
    with state._heap.frame(state, (local_t2p_l13558_dc090ac9e0_0, local_t2p_l13559_90d11d18a1_1, local_t2p_l13560_223ef43a1b_2, local_t2p_l13561_04e0b87bb5_3, local_t2p_l13562_7e96d6a2bd_4, local_t2p_l13563_00b3058573_5, local_t2p_l13564_7a37e37bee_6, local_t2p_l13565_2a4cd14791_7, local_t2p_l13566_96d5726b8c_8, local_t2p_l13567_abd2c30302_9, local_t2p_l13568_d321c97f2e_10, local_t2p_l13569_7e5e446306_11, local_t2p_l13570_3d8542ebb7_12, local_t2p_l13571_311e82803f_13, local_t2p_l13572_fd1f73d022_14, local_t2p_l13573_4275fefeee_15, local_t2p_l13574_74a41efe3e_16, local_t2p_l13575_a554352e02_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13575_a554352e02_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("row_36053")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13575_a554352e02_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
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
                value_27 = local_t2p_l13575_a554352e02_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13558_dc090ac9e0_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13559_90d11d18a1_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13560_223ef43a1b_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13561_04e0b87bb5_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13562_7e96d6a2bd_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13563_00b3058573_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13564_7a37e37bee_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13565_2a4cd14791_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13566_96d5726b8c_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13567_abd2c30302_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13568_d321c97f2e_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13569_7e5e446306_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13570_3d8542ebb7_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13571_311e82803f_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13572_fd1f73d022_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13573_4275fefeee_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13574_74a41efe3e_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35905_36_f46e581728(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35905_36_f46e581728, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35905_36_f46e581728), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71 = False
def fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71(state, local_t2p_l13768_0490bb9f18_0, local_t2p_l13769_5f1ef56612_1, local_t2p_l13770_0fbabdf1fd_2, local_t2p_l13771_69464d719c_3, local_t2p_l13772_5d6d35ceaf_4, local_t2p_l13773_29095eaf9b_5, local_t2p_l13774_17df498beb_6, local_t2p_l13775_5bb4317826_7, local_t2p_l13776_4b3db11033_8, local_t2p_l13777_7b62cd9b52_9, local_t2p_l13778_e4c276d921_10, local_t2p_l13779_d4e3e841be_11, local_t2p_l13780_9371ec1e38_12, local_t2p_l13781_23271083b8_13, local_t2p_l13782_d5ca96c646_14, local_t2p_l13783_46be82e441_15, local_t2p_l13784_b2b1255bfa_16, local_t2p_l13785_beb8225738_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71 = True
    with state._heap.frame(state, (local_t2p_l13768_0490bb9f18_0, local_t2p_l13769_5f1ef56612_1, local_t2p_l13770_0fbabdf1fd_2, local_t2p_l13771_69464d719c_3, local_t2p_l13772_5d6d35ceaf_4, local_t2p_l13773_29095eaf9b_5, local_t2p_l13774_17df498beb_6, local_t2p_l13775_5bb4317826_7, local_t2p_l13776_4b3db11033_8, local_t2p_l13777_7b62cd9b52_9, local_t2p_l13778_e4c276d921_10, local_t2p_l13779_d4e3e841be_11, local_t2p_l13780_9371ec1e38_12, local_t2p_l13781_23271083b8_13, local_t2p_l13782_d5ca96c646_14, local_t2p_l13783_46be82e441_15, local_t2p_l13784_b2b1255bfa_16, local_t2p_l13785_beb8225738_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13785_beb8225738_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("specifier_35912")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13785_beb8225738_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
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
                value_27 = local_t2p_l13785_beb8225738_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13768_0490bb9f18_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13769_5f1ef56612_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13770_0fbabdf1fd_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13771_69464d719c_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13772_5d6d35ceaf_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13773_29095eaf9b_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13774_17df498beb_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13775_5bb4317826_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13776_4b3db11033_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13777_7b62cd9b52_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13778_e4c276d921_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13779_d4e3e841be_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13780_9371ec1e38_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13781_23271083b8_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13782_d5ca96c646_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13783_46be82e441_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13784_b2b1255bfa_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35905_35_835dae485d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35905_35_835dae485d, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_35905_35_835dae485d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_a885f4d4e0 = False
def fn_boot_1_script_src_mjs_t2p_async_35905_35_a885f4d4e0(state, local_t2p_l13786_8513c0600a_0, local_t2p_l13787_8a4dca4d77_1, local_t2p_l13788_70bafe5327_2, local_t2p_l13789_a85ba9c063_3, local_t2p_l13790_b9869c68b1_4, local_t2p_l13791_e9c5cc5ce0_5, local_t2p_l13792_cc90361082_6, local_t2p_l13793_dff7196fd5_7, local_t2p_l13794_9cfbf92509_8, local_t2p_l13795_2f654122fc_9, local_t2p_l13796_e6f14c28ad_10, local_t2p_l13797_1899d2e72b_11, local_t2p_l13798_dedad6e088_12, local_t2p_l13799_7ffec9dad7_13, local_t2p_l13800_b74a344647_14, local_t2p_l13801_e7f1e00d7e_15, local_t2p_l13802_0eb1687414_16, local_t2p_l13803_65da5d14c9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_35_a885f4d4e0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_a885f4d4e0, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_a885f4d4e0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_a885f4d4e0 = True
    with state._heap.frame(state, (local_t2p_l13786_8513c0600a_0, local_t2p_l13787_8a4dca4d77_1, local_t2p_l13788_70bafe5327_2, local_t2p_l13789_a85ba9c063_3, local_t2p_l13790_b9869c68b1_4, local_t2p_l13791_e9c5cc5ce0_5, local_t2p_l13792_cc90361082_6, local_t2p_l13793_dff7196fd5_7, local_t2p_l13794_9cfbf92509_8, local_t2p_l13795_2f654122fc_9, local_t2p_l13796_e6f14c28ad_10, local_t2p_l13797_1899d2e72b_11, local_t2p_l13798_dedad6e088_12, local_t2p_l13799_7ffec9dad7_13, local_t2p_l13800_b74a344647_14, local_t2p_l13801_e7f1e00d7e_15, local_t2p_l13802_0eb1687414_16, local_t2p_l13803_65da5d14c9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13803_65da5d14c9_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13803_65da5d14c9_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:35912:35921:parameterInput")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_25)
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
                value_27 = local_t2p_l13803_65da5d14c9_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13786_8513c0600a_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13787_8a4dca4d77_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13788_70bafe5327_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13789_a85ba9c063_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13790_b9869c68b1_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13791_e9c5cc5ce0_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13792_cc90361082_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13793_dff7196fd5_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13794_9cfbf92509_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13795_2f654122fc_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13796_e6f14c28ad_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13797_1899d2e72b_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13798_dedad6e088_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13799_7ffec9dad7_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13800_b74a344647_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13801_e7f1e00d7e_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13802_0eb1687414_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_35905_35_3c3a297a71), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_36834____5ae8f52f60 = False
def fn_boot_1_script_src_mjs_t2p_call_36834____5ae8f52f60(state, local_t2p_l14269_216ae954e9_0, local_t2p_l14270_a34152a846_1, local_t2p_l14271_f0def0ef5b_2, local_t2p_l14272_700bf69f6c_3, local_t2p_l14273_49c211c436_4, local_t2p_l14274_2d2fed6e44_5, local_t2p_l14275_6758c8d31b_6, local_t2p_l14276_f314fe9780_7, local_t2p_l14277_4d5e6d9832_8, local_t2p_l14278_141c25914e_9, local_t2p_l14279_946f5ee4f4_10, local_t2p_l14280_efe48d538d_11, local_t2p_l14281_9ebb83d0cc_12, local_t2p_l14282_6e8eeb434d_13, local_t2p_l14283_941fdce2f7_14, local_t2p_l14284_f6aeeecd8e_15, local_t2p_l14285_bdc597be7c_16, local_t2p_l14286_8c88959ebe_17, local_t2p_l14287_4c59842fde_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_36834____5ae8f52f60"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_36834____5ae8f52f60, unit_4546ae49b926, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_36834____5ae8f52f60:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_36834____5ae8f52f60 = True
    with state._heap.frame(state, (local_t2p_l14269_216ae954e9_0, local_t2p_l14270_a34152a846_1, local_t2p_l14271_f0def0ef5b_2, local_t2p_l14272_700bf69f6c_3, local_t2p_l14273_49c211c436_4, local_t2p_l14274_2d2fed6e44_5, local_t2p_l14275_6758c8d31b_6, local_t2p_l14276_f314fe9780_7, local_t2p_l14277_4d5e6d9832_8, local_t2p_l14278_141c25914e_9, local_t2p_l14279_946f5ee4f4_10, local_t2p_l14280_efe48d538d_11, local_t2p_l14281_9ebb83d0cc_12, local_t2p_l14282_6e8eeb434d_13, local_t2p_l14283_941fdce2f7_14, local_t2p_l14284_f6aeeecd8e_15, local_t2p_l14285_bdc597be7c_16, local_t2p_l14286_8c88959ebe_17, local_t2p_l14287_4c59842fde_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l14269_216ae954e9_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l14270_a34152a846_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l14271_f0def0ef5b_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l14272_700bf69f6c_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l14273_49c211c436_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l14274_2d2fed6e44_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l14275_6758c8d31b_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l14276_f314fe9780_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l14277_4d5e6d9832_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l14278_141c25914e_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l14279_946f5ee4f4_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l14280_efe48d538d_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l14281_9ebb83d0cc_12.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l14282_6e8eeb434d_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l14283_941fdce2f7_14.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l14284_f6aeeecd8e_15.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l14285_bdc597be7c_16.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l14286_8c88959ebe_17.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l14287_4c59842fde_18.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(0.0)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_method_36834___4a623c0c7f(state, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_60)
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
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

_linked_fn_boot_1_script_src_mjs_t2p_call_37299____74bb2e009e = False
def fn_boot_1_script_src_mjs_t2p_call_37299____74bb2e009e(state, local_t2p_l14756_380ad7cead_0, local_t2p_l14757_4a470d53ed_1, local_t2p_l14758_3beb823ba5_2, local_t2p_l14759_c467954f8b_3, local_t2p_l14760_922bb85f19_4, local_t2p_l14761_f12b0048a1_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_37299____74bb2e009e"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_37299____74bb2e009e, unit_06e791b0c2d8, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_37299____74bb2e009e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_37299____74bb2e009e = True
    with state._heap.frame(state, (local_t2p_l14756_380ad7cead_0, local_t2p_l14757_4a470d53ed_1, local_t2p_l14758_3beb823ba5_2, local_t2p_l14759_c467954f8b_3, local_t2p_l14760_922bb85f19_4, local_t2p_l14761_f12b0048a1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l14756_380ad7cead_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l14757_4a470d53ed_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l14761_f12b0048a1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l14758_3beb823ba5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l14759_c467954f8b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l14761_f12b0048a1_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_fn_37299____092a191069(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_boot_1_script_src_mjs_t2p_call_37811____5dbe35d2b4 = False
def fn_boot_1_script_src_mjs_t2p_call_37811____5dbe35d2b4(state, local_t2p_l14928_b564bb12c7_0, local_t2p_l14929_712ded1f50_1, local_t2p_l14930_e41639c863_2, local_t2p_l14931_8559055740_3, local_t2p_l14932_8fef769ee1_4, local_t2p_l14933_888db49b26_5, local_t2p_l14934_babe52ac5b_6, local_t2p_l14935_ed864379b2_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_37811____5dbe35d2b4"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_37811____5dbe35d2b4, unit_72981a21d3ff, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_37811____5dbe35d2b4:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_37811____5dbe35d2b4 = True
    with state._heap.frame(state, (local_t2p_l14928_b564bb12c7_0, local_t2p_l14929_712ded1f50_1, local_t2p_l14930_e41639c863_2, local_t2p_l14931_8559055740_3, local_t2p_l14932_8fef769ee1_4, local_t2p_l14933_888db49b26_5, local_t2p_l14934_babe52ac5b_6, local_t2p_l14935_ed864379b2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l14928_b564bb12c7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l14929_712ded1f50_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l14930_e41639c863_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l14931_8559055740_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l14935_ed864379b2_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l14932_8fef769ee1_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14933_888db49b26_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l14935_ed864379b2_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_fn_37811____345cda788f(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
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
