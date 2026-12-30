# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1(state, local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, local_t2p_l380_2a14d53fa9_3, local_t2p_l381_1f63369ed3_4, local_t2p_l382_eec980ca0d_5, local_t2p_l383_c3ad26a57c_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f0048b09c1 = True
    with state._heap.frame(state, (local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, local_t2p_l380_2a14d53fa9_3, local_t2p_l381_1f63369ed3_4, local_t2p_l382_eec980ca0d_5, local_t2p_l383_c3ad26a57c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l383_c3ad26a57c_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275(state, local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, local_t2p_l493_fa8f39ed4f_2, local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4, local_t2p_l496_5b2a6fdfe1_5, local_t2p_l497_ae6655a79d_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275 = True
    with state._heap.frame(state, (local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, local_t2p_l493_fa8f39ed4f_2, local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4, local_t2p_l496_5b2a6fdfe1_5, local_t2p_l497_ae6655a79d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l497_ae6655a79d_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l497_ae6655a79d_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l491_126243e8fb_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l492_e3178678e3_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l493_fa8f39ed4f_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l494_ab787e6efb_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l495_67f356c5ec_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l496_5b2a6fdfe1_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture3.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture4.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture5.get()
                        value_40 = _Cell(value_39)
                        return value_26(value_29, value_31, value_34, value_36, value_38, value_40)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_41 = _roots.keep(value_26(value_15, value_17, value_19, value_21, value_23, value_25))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_9, value_13, value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a(state, local_t2p_l590_c8a82b8591_0, local_t2p_l591_f4ccb114d8_1, local_t2p_l592_8741627745_2, local_t2p_l593_49880a0aff_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a, unit_514c3ba0a3be, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a = True
    with state._heap.frame(state, (local_t2p_l590_c8a82b8591_0, local_t2p_l591_f4ccb114d8_1, local_t2p_l592_8741627745_2, local_t2p_l593_49880a0aff_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l591_f4ccb114d8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l593_49880a0aff_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l590_c8a82b8591_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l593_49880a0aff_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_runDisposable_91451b51e5(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226(state, local_t2p_l782_9fb05ece17_0, local_t2p_l783_2669cbf378_1, local_t2p_l784_c1f4f6aa18_2, local_t2p_l785_e1d90031cb_3, local_t2p_l786_6ad99cade3_4, local_t2p_l787_046bc2e8f1_5, local_t2p_l788_cc7389185a_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226 = True
    with state._heap.frame(state, (local_t2p_l782_9fb05ece17_0, local_t2p_l783_2669cbf378_1, local_t2p_l784_c1f4f6aa18_2, local_t2p_l785_e1d90031cb_3, local_t2p_l786_6ad99cade3_4, local_t2p_l787_046bc2e8f1_5, local_t2p_l788_cc7389185a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l784_c1f4f6aa18_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l789_b9b5eeef75_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l789_b9b5eeef75_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("removeWrapper")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_18, value_19, value_20)
                _stmt_stack[-1].append(value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l783_2669cbf378_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l785_e1d90031cb_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_35 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(True)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l790_c854a6275b_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l790_c854a6275b_37)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_39 = local_t2p_l783_2669cbf378_1.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l790_c854a6275b_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l790_c854a6275b_37
                                value_45 = value_44
                            value_46 = _roots.keep(value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7(state, local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7 = True
    with state._heap.frame(state, (local_t2p_l1145_410750a4d8_0, local_t2p_l1146_cfff42b6f7_1, local_t2p_l1147_0f0441cc3f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("oldState")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1148_47a2de92d5_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1148_47a2de92d5_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = _Cell("wasReady")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1149_9821e3a5c3_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1149_9821e3a5c3_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l1148_47a2de92d5_6
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1146_cfff42b6f7_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("state")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l1149_9821e3a5c3_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1146_cfff42b6f7_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("isReady")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l1146_cfff42b6f7_1.get()
                        local_t2p_l1150_5c304d2740_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1150_5c304d2740_28)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_30 = "state"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        local_t2p_l1151_df4acaaa09_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l1151_df4acaaa09_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l1147_0f0441cc3f_2.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_37 = _Vector([], 0)
                                            local_t2p_l1152_98e9b8f484_37 = _roots.bind(_Cell(value_37))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_39 = _roots.keep(local_t2p_l1152_98e9b8f484_37)
                                        value_40 = value_39
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("callback")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(True)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_34, value_36, value_41, value_42, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l1153_6cd3bb7472_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l1153_6cd3bb7472_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = local_t2p_l1153_6cd3bb7472_44
                                value_47 = value_46.tag
                                value_48 = value_47 == 0
                                value_49 = value_48
                                if not value_48:
                                    value_50 = local_t2p_l1153_6cd3bb7472_44
                                    value_51 = value_50.tag
                                    value_52 = value_51 == 1
                                    value_49 = value_52
                                if value_49:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_54 = local_t2p_l1146_cfff42b6f7_1.get()
                                            local_t2p_l1154_e0e91b4285_54 = value_54
                                            _roots.scopes[-1].append(local_t2p_l1154_e0e91b4285_54)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_56 = local_t2p_l1154_e0e91b4285_54
                                            value_57 = _Cell(value_56)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = "_getState"
                                            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                                            _stmt_stack[-1].append(value_61)
                                            local_t2p_l1155_4e1c5f6b6a_61 = value_61
                                            _roots.scopes[-1].append(local_t2p_l1155_4e1c5f6b6a_61)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_63 = local_t2p_l1154_e0e91b4285_54
                                            value_64 = _Cell(value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = local_t2p_l1155_4e1c5f6b6a_61
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                                            _stmt_stack[-1].append(value_67)
                                            local_t2p_l1156_b2736ff5fa_67 = value_67
                                            _roots.scopes[-1].append(local_t2p_l1156_b2736ff5fa_67)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_69 = local_t2p_l1156_b2736ff5fa_67
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l1154_e0e91b4285_54
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = local_t2p_l1155_4e1c5f6b6a_61
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        def value_75():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_76 = _Vector([], 0)
                                                    local_t2p_l1157_6c11c070c5_76 = _roots.bind(_Cell(value_76))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_78 = _roots.keep(local_t2p_l1157_6c11c070c5_76)
                                                value_79 = value_78
                                            return value_79
                                        value_80 = _roots.keep(value_75())
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = value_82
                                    value_53 = value_83
                                else:
                                    value_84 = local_t2p_l1153_6cd3bb7472_44
                                    value_53 = value_84
                                value_85 = _roots.keep(value_53)
                            local_t2p_l1158_8d21511e14_85 = value_85
                            _roots.scopes[-1].append(local_t2p_l1158_8d21511e14_85)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_87 = local_t2p_l1150_5c304d2740_28
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l1151_df4acaaa09_31
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l1158_8d21511e14_85
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(True)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_88, value_90, value_92, value_93)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = local_t2p_l1158_8d21511e14_85
                        value_96 = value_95
                    value_97 = _roots.keep(value_96)
            except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l1148_47a2de92d5_6
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l1146_cfff42b6f7_1.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("state")
                _stmt_stack[-1].append(value_104)
                value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_101, value_106)
                value_108 = value_107
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_110)
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_112)
                        raise _Return(value_112)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_113 = local_t2p_l1146_cfff42b6f7_1.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("state")
                _stmt_stack[-1].append(value_115)
                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = 5.0
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_117, value_120)
                value_122 = value_121
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_124)
                if value_125:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l1146_cfff42b6f7_1.get()
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell("_execution")
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                                _stmt_stack[-1].append(value_129)
                                local_t2p_l1159_12f04476ea_129 = value_129
                                _roots.scopes[-1].append(local_t2p_l1159_12f04476ea_129)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_131 = local_t2p_l1159_12f04476ea_129
                            value_132 = value_131.tag
                            value_133 = value_132 == 0
                            value_134 = value_133
                            if not value_133:
                                value_135 = local_t2p_l1159_12f04476ea_129
                                value_136 = value_135.tag
                                value_137 = value_136 == 1
                                value_134 = value_137
                            if value_134:
                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_139)
                                value_138 = value_139
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_140 = local_t2p_l1159_12f04476ea_129
                                        value_141 = _Cell(value_140)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = _Cell("controller")
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_141, value_142)
                                        _stmt_stack[-1].append(value_143)
                                        local_t2p_l1160_6c8c034605_143 = _roots.bind(_Cell(value_143))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_145 = local_t2p_l1160_6c8c034605_143.get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = value_145.tag
                                    value_147 = value_146 == 0
                                    value_148 = value_147
                                    if not value_147:
                                        value_149 = local_t2p_l1160_6c8c034605_143.get()
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = value_149.tag
                                        value_151 = value_150 == 1
                                        value_148 = value_151
                                    if value_148:
                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_153)
                                        value_152 = value_153
                                    else:
                                        def value_154():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_155 = local_t2p_l1160_6c8c034605_143.get()
                                                    local_t2p_l1161_eed74e8b28_155 = value_155
                                                    _roots.scopes[-1].append(local_t2p_l1161_eed74e8b28_155)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_157 = local_t2p_l1161_eed74e8b28_155
                                                    value_158 = _Cell(value_157)
                                                    _stmt_stack[-1].append(value_158)
                                                    value_159 = "abort"
                                                    value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = _Cell(value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                                                    _stmt_stack[-1].append(value_162)
                                                    local_t2p_l1162_e6a8369cc0_162 = value_162
                                                    _roots.scopes[-1].append(local_t2p_l1162_e6a8369cc0_162)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_164 = local_t2p_l1161_eed74e8b28_155
                                                    value_165 = _Cell(value_164)
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = local_t2p_l1162_e6a8369cc0_162
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                                                    _stmt_stack[-1].append(value_168)
                                                    local_t2p_l1163_0385e4fdb4_168 = value_168
                                                    _roots.scopes[-1].append(local_t2p_l1163_0385e4fdb4_168)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_170 = local_t2p_l1163_0385e4fdb4_168
                                                value_171 = _Cell(value_170)
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = local_t2p_l1161_eed74e8b28_155
                                                value_173 = _Cell(value_172)
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = local_t2p_l1162_e6a8369cc0_162
                                                value_175 = _Cell(value_174)
                                                _stmt_stack[-1].append(value_175)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_176 = _Vector([], 0)
                                                        local_t2p_l1164_4b9bf41520_176 = _roots.bind(_Cell(value_176))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_178 = _roots.keep(local_t2p_l1164_4b9bf41520_176)
                                                    value_179 = value_178
                                                value_180 = _Cell(value_179)
                                                _stmt_stack[-1].append(value_180)
                                                value_181 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_180)
                                                _stmt_stack[-1].append(value_181)
                                                value_182 = value_181
                                            return value_182
                                        value_183 = _roots.keep(value_154())
                                        value_152 = value_183
                                    value_184 = _roots.keep(value_152)
                                value_138 = value_184
                            value_185 = _roots.keep(value_138)
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_186 = local_t2p_l1146_cfff42b6f7_1.get()
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell("context")
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_187, value_188)
                        _stmt_stack[-1].append(value_189)
                        local_t2p_l1165_8bd52573a1_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l1165_8bd52573a1_189)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_191 = local_t2p_l1165_8bd52573a1_189
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = "emit"
                        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_192, value_195)
                        _stmt_stack[-1].append(value_196)
                        local_t2p_l1166_b1b476dc6f_196 = value_196
                        _roots.scopes[-1].append(local_t2p_l1166_b1b476dc6f_196)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_198 = local_t2p_l1165_8bd52573a1_189
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = local_t2p_l1166_b1b476dc6f_196
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_199, value_201)
                        _stmt_stack[-1].append(value_202)
                        local_t2p_l1167_fd2efa5cf4_202 = value_202
                        _roots.scopes[-1].append(local_t2p_l1167_fd2efa5cf4_202)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_204 = local_t2p_l1167_fd2efa5cf4_202
                    value_205 = _Cell(value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = local_t2p_l1165_8bd52573a1_189
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = local_t2p_l1166_b1b476dc6f_196
                    value_209 = _Cell(value_208)
                    _stmt_stack[-1].append(value_209)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_210 = "internal/status"
                            value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = local_t2p_l1146_cfff42b6f7_1.get()
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = local_t2p_l1148_47a2de92d5_6
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = _roots.keep(_Vector([value_212, value_214, value_218], 3))
                            local_t2p_l1168_3f78e27409_219 = _roots.bind(_Cell(value_219))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_221 = _roots.keep(local_t2p_l1168_3f78e27409_219)
                        value_222 = value_221
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_205, value_207, value_209, value_223)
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
            _stmt_stack.append([])
            try:
                value_226 = local_t2p_l1149_9821e3a5c3_10
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l1146_cfff42b6f7_1.get()
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell("isReady")
                _stmt_stack[-1].append(value_232)
                value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_231, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_229, value_234)
                value_236 = value_235
                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_236,))
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_238)
                if value_239:
                    _stmt_stack.append([])
                    try:
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_240)
                        raise _Return(value_240)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_241 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell(True)
                                _stmt_stack[-1].append(value_242)
                                value_243 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_241, value_242)
                                _stmt_stack[-1].append(value_243)
                                local_t2p_l1169_09211bbcc4_243 = value_243
                                _roots.scopes[-1].append(local_t2p_l1169_09211bbcc4_243)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_245 = local_t2p_l1169_09211bbcc4_243
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = "ownKeys"
                                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
                                _stmt_stack[-1].append(value_248)
                                value_249 = _Cell(value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_246, value_249)
                                _stmt_stack[-1].append(value_250)
                                local_t2p_l1170_35fe6f9258_250 = value_250
                                _roots.scopes[-1].append(local_t2p_l1170_35fe6f9258_250)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_252 = local_t2p_l1169_09211bbcc4_243
                                value_253 = _Cell(value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = local_t2p_l1170_35fe6f9258_250
                                value_255 = _Cell(value_254)
                                _stmt_stack[-1].append(value_255)
                                value_256 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_253, value_255)
                                _stmt_stack[-1].append(value_256)
                                local_t2p_l1171_ea6239606a_256 = value_256
                                _roots.scopes[-1].append(local_t2p_l1171_ea6239606a_256)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_258 = local_t2p_l1171_ea6239606a_256
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = local_t2p_l1169_09211bbcc4_243
                            value_261 = _Cell(value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = local_t2p_l1170_35fe6f9258_250
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_264 = local_t2p_l1146_cfff42b6f7_1.get()
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _Cell(value_264)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_265, value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = _Cell(value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = _Cell("reflect")
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_268, value_269)
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = _Cell(value_270)
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = _Cell("store")
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_271, value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = _roots.keep(_Vector([value_274], 1))
                                    local_t2p_l1172_1d2f792765_275 = _roots.bind(_Cell(value_275))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_277 = _roots.keep(local_t2p_l1172_1d2f792765_275)
                                value_278 = value_277
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_259, value_261, value_263, value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = value_280
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_282)
                        _stmt_stack[-1].append(value_283)
                        local_t2p_l1173_1088a66643_283 = _roots.bind(_Cell(value_283))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_285 = local_t2p_l1173_1088a66643_283.get()
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell(0.0)
                        _stmt_stack[-1].append(value_287)
                        value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_286, value_287)
                        local_t2p_l1174_300cd6e339_288 = value_288
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_290 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_292 = local_t2p_l1174_300cd6e339_288
                                            value_293 = value_292 >= 0.0
                                            value_294 = value_293
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_294:
                                            break
                                        try:
                                            def value_295():
                                                nonlocal local_t2p_l1174_300cd6e339_288
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_296 = local_t2p_l1173_1088a66643_283.get()
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = _Cell(value_296)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = local_t2p_l1174_300cd6e339_288
                                                        value_299 = _Cell(value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_297, value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        local_t2p_l1175_28e549dce9_300 = value_300
                                                        _roots.scopes[-1].append(local_t2p_l1175_28e549dce9_300)
                                                    with _roots.heap.statement_context:
                                                        value_302 = _Cell("impl")
                                                        _stmt_stack[-1].append(value_302)
                                                        value_303 = _Cell(False)
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_302, value_303)
                                                        _stmt_stack[-1].append(value_304)
                                                        local_t2p_l1176_0132ea759c_304 = value_304
                                                        _roots.scopes[-1].append(local_t2p_l1176_0132ea759c_304)
                                                    with _roots.heap.statement_context:
                                                        value_306 = local_t2p_l1176_0132ea759c_304
                                                        value_307 = _Cell(value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = local_t2p_l1146_cfff42b6f7_1.get()
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = _Cell(value_308)
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = _Cell("ctx")
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_309, value_310)
                                                        _stmt_stack[-1].append(value_311)
                                                        value_312 = _Cell(value_311)
                                                        _stmt_stack[-1].append(value_312)
                                                        value_313 = _Cell("reflect")
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_312, value_313)
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = _Cell(value_314)
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = _Cell("store")
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_315, value_316)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = local_t2p_l1175_28e549dce9_300
                                                        value_320 = _Cell(value_319)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_318, value_320)
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = _Cell(value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_307, value_322)
                                                    with _roots.heap.statement_context:
                                                        value_324 = local_t2p_l1176_0132ea759c_304
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325)
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = _Cell("ctx")
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_327, value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        value_330 = _Cell(value_329)
                                                        _stmt_stack[-1].append(value_330)
                                                        value_331 = _Cell("fiber")
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_330, value_331)
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = local_t2p_l1146_cfff42b6f7_1.get()
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = _Cell(value_334)
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_333, value_335)
                                                        value_337 = not (value_336)
                                                        value_338 = value_337
                                                        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_338,))
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = _Cell(value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_340)
                                                        if value_341:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_342 = local_t2p_l1146_cfff42b6f7_1.get()
                                                                        _stmt_stack[-1].append(value_342)
                                                                        value_343 = _Cell(value_342)
                                                                        _stmt_stack[-1].append(value_343)
                                                                        value_344 = _Cell("ctx")
                                                                        _stmt_stack[-1].append(value_344)
                                                                        value_345 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_343, value_344)
                                                                        _stmt_stack[-1].append(value_345)
                                                                        local_t2p_l1177_430b8f22ad_345 = value_345
                                                                        _roots.scopes[-1].append(local_t2p_l1177_430b8f22ad_345)
                                                                    with _roots.heap.statement_context:
                                                                        value_347 = local_t2p_l1177_430b8f22ad_345
                                                                        value_348 = _Cell(value_347)
                                                                        _stmt_stack[-1].append(value_348)
                                                                        value_349 = "isolate"
                                                                        value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
                                                                        _stmt_stack[-1].append(value_350)
                                                                        value_351 = _Cell(value_350)
                                                                        _stmt_stack[-1].append(value_351)
                                                                        value_352 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_348, value_351)
                                                                        _stmt_stack[-1].append(value_352)
                                                                        local_t2p_l1178_c094519707_352 = value_352
                                                                        _roots.scopes[-1].append(local_t2p_l1178_c094519707_352)
                                                                    with _roots.heap.statement_context:
                                                                        value_354 = local_t2p_l1177_430b8f22ad_345
                                                                        value_355 = _Cell(value_354)
                                                                        _stmt_stack[-1].append(value_355)
                                                                        value_356 = local_t2p_l1178_c094519707_352
                                                                        value_357 = _Cell(value_356)
                                                                        _stmt_stack[-1].append(value_357)
                                                                        value_358 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_355, value_357)
                                                                        _stmt_stack[-1].append(value_358)
                                                                        local_t2p_l1179_e093c216ba_358 = value_358
                                                                        _roots.scopes[-1].append(local_t2p_l1179_e093c216ba_358)
                                                                    value_360 = local_t2p_l1179_e093c216ba_358
                                                                    value_361 = _Cell(value_360)
                                                                    _stmt_stack[-1].append(value_361)
                                                                    value_362 = local_t2p_l1177_430b8f22ad_345
                                                                    value_363 = _Cell(value_362)
                                                                    _stmt_stack[-1].append(value_363)
                                                                    value_364 = local_t2p_l1178_c094519707_352
                                                                    value_365 = _Cell(value_364)
                                                                    _stmt_stack[-1].append(value_365)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_366 = local_t2p_l1176_0132ea759c_304
                                                                            value_367 = _Cell(value_366)
                                                                            _stmt_stack[-1].append(value_367)
                                                                            value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367)
                                                                            _stmt_stack[-1].append(value_368)
                                                                            value_369 = _Cell(value_368)
                                                                            _stmt_stack[-1].append(value_369)
                                                                            value_370 = _Cell("name")
                                                                            _stmt_stack[-1].append(value_370)
                                                                            value_371 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_369, value_370)
                                                                            _stmt_stack[-1].append(value_371)
                                                                            value_372 = _Cell(value_371)
                                                                            _stmt_stack[-1].append(value_372)
                                                                            value_373 = local_t2p_l1176_0132ea759c_304
                                                                            value_374 = _Cell(value_373)
                                                                            _stmt_stack[-1].append(value_374)
                                                                            value_375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_374)
                                                                            _stmt_stack[-1].append(value_375)
                                                                            value_376 = _Cell(value_375)
                                                                            _stmt_stack[-1].append(value_376)
                                                                            value_377 = _Cell("isolate")
                                                                            _stmt_stack[-1].append(value_377)
                                                                            value_378 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_376, value_377)
                                                                            _stmt_stack[-1].append(value_378)
                                                                            value_379 = _Cell(value_378)
                                                                            _stmt_stack[-1].append(value_379)
                                                                            value_380 = _roots.keep(_Vector([value_372, value_379], 2))
                                                                            local_t2p_l1180_69ee3a64e9_380 = _roots.bind(_Cell(value_380))
                                                                        value_382 = _roots.keep(local_t2p_l1180_69ee3a64e9_380)
                                                                        value_383 = value_382
                                                                    value_384 = _Cell(value_383)
                                                                    _stmt_stack[-1].append(value_384)
                                                                    value_385 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_361, value_363, value_365, value_384)
                                                                    _stmt_stack[-1].append(value_385)
                                                                    value_386 = value_385
                                                                value_387 = _Cell(value_386)
                                                                _stmt_stack[-1].append(value_387)
                                                                value_388 = _Cell("reflect")
                                                                _stmt_stack[-1].append(value_388)
                                                                value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_387, value_388)
                                                                _stmt_stack[-1].append(value_389)
                                                                local_t2p_l1181_a60fc97425_389 = value_389
                                                                _roots.scopes[-1].append(local_t2p_l1181_a60fc97425_389)
                                                            with _roots.heap.statement_context:
                                                                value_391 = local_t2p_l1181_a60fc97425_389
                                                                value_392 = _Cell(value_391)
                                                                _stmt_stack[-1].append(value_392)
                                                                value_393 = "notify"
                                                                value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_393,))
                                                                _stmt_stack[-1].append(value_394)
                                                                value_395 = _Cell(value_394)
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_392, value_395)
                                                                _stmt_stack[-1].append(value_396)
                                                                local_t2p_l1182_251035fd7c_396 = value_396
                                                                _roots.scopes[-1].append(local_t2p_l1182_251035fd7c_396)
                                                            with _roots.heap.statement_context:
                                                                value_398 = local_t2p_l1181_a60fc97425_389
                                                                value_399 = _Cell(value_398)
                                                                _stmt_stack[-1].append(value_399)
                                                                value_400 = local_t2p_l1182_251035fd7c_396
                                                                value_401 = _Cell(value_400)
                                                                _stmt_stack[-1].append(value_401)
                                                                value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_399, value_401)
                                                                _stmt_stack[-1].append(value_402)
                                                                local_t2p_l1183_8fe28f77ba_402 = value_402
                                                                _roots.scopes[-1].append(local_t2p_l1183_8fe28f77ba_402)
                                                            value_404 = local_t2p_l1183_8fe28f77ba_402
                                                            value_405 = _Cell(value_404)
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = local_t2p_l1181_a60fc97425_389
                                                            value_407 = _Cell(value_406)
                                                            _stmt_stack[-1].append(value_407)
                                                            value_408 = local_t2p_l1182_251035fd7c_396
                                                            value_409 = _Cell(value_408)
                                                            _stmt_stack[-1].append(value_409)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_410 = local_t2p_l1176_0132ea759c_304
                                                                            value_411 = _Cell(value_410)
                                                                            _stmt_stack[-1].append(value_411)
                                                                            value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                                                                            _stmt_stack[-1].append(value_412)
                                                                            value_413 = _Cell(value_412)
                                                                            _stmt_stack[-1].append(value_413)
                                                                            value_414 = _Cell("name")
                                                                            _stmt_stack[-1].append(value_414)
                                                                            value_415 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_413, value_414)
                                                                            _stmt_stack[-1].append(value_415)
                                                                            value_416 = _Cell(value_415)
                                                                            _stmt_stack[-1].append(value_416)
                                                                            value_417 = _roots.keep(_Vector([value_416], 1))
                                                                            local_t2p_l1184_b10d0301a2_417 = _roots.bind(_Cell(value_417))
                                                                        value_419 = _roots.keep(local_t2p_l1184_b10d0301a2_417)
                                                                        value_420 = value_419
                                                                    value_421 = _Cell(value_420)
                                                                    _stmt_stack[-1].append(value_421)
                                                                    value_422 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_421)
                                                                    _stmt_stack[-1].append(value_422)
                                                                    value_423 = _Cell(value_422)
                                                                    _stmt_stack[-1].append(value_423)
                                                                    value_424 = _roots.keep(_Vector([value_423], 1))
                                                                    local_t2p_l1185_7b73861719_424 = _roots.bind(_Cell(value_424))
                                                                value_426 = _roots.keep(local_t2p_l1185_7b73861719_424)
                                                                value_427 = value_426
                                                            value_428 = _Cell(value_427)
                                                            _stmt_stack[-1].append(value_428)
                                                            value_429 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_405, value_407, value_409, value_428)
                                                            _stmt_stack[-1].append(value_429)
                                                            value_430 = value_429
                                            value_295()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_431():
                                                nonlocal local_t2p_l1174_300cd6e339_288
                                                _stmt_stack.append([])
                                                try:
                                                    value_432 = local_t2p_l1173_1088a66643_283.get()
                                                    _stmt_stack[-1].append(value_432)
                                                    value_433 = _Cell(value_432)
                                                    _stmt_stack[-1].append(value_433)
                                                    value_434 = local_t2p_l1174_300cd6e339_288
                                                    value_435 = value_434 + 1.0
                                                    value_436 = _Cell(value_435)
                                                    _stmt_stack[-1].append(value_436)
                                                    value_437 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_433, value_436)
                                                    local_t2p_l1174_300cd6e339_288 = value_437
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_431()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_291:
                                if value_291.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1186_950a6d2e5f_437 = _roots.bind(_Cell(value_291.value))
                                        with _roots.heap.statement_context:
                                            value_439 = None
                                            try:
                                                try:
                                                    def value_441():
                                                        nonlocal local_t2p_l1174_300cd6e339_288
                                                        with _roots.heap.statement_context:
                                                            value_442 = local_t2p_l1173_1088a66643_283.get()
                                                            _stmt_stack[-1].append(value_442)
                                                            value_443 = _Cell(value_442)
                                                            _stmt_stack[-1].append(value_443)
                                                            value_444 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_443)
                                                    value_441()
                                                except _Thrown as value_440:
                                                    if value_440.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1187_2a81d63ded_444 = _roots.bind(_Cell(value_440.value))
                                                    else:
                                                        raise
                                            except BaseException as value_440:
                                                value_439 = value_440
                                            if not isinstance(value_439, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_439):
                                                        pass
                                                except BaseException as value_440:
                                                    value_439 = value_440
                                            if value_439 is not None:
                                                raise value_439
                                        _stmt_stack.append([])
                                        try:
                                            value_446 = local_t2p_l1186_950a6d2e5f_437.get()
                                            _stmt_stack[-1].append(value_446)
                                            raise _Thrown("_exception_e18b50ad06c684", value_446, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_291:
                            value_290 = value_291
                        if not isinstance(value_290, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_290):
                                    _stmt_stack.append([])
                                    try:
                                        value_447 = local_t2p_l1173_1088a66643_283.get()
                                        _stmt_stack[-1].append(value_447)
                                        value_448 = _Cell(value_447)
                                        _stmt_stack[-1].append(value_448)
                                        value_449 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_448)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_291:
                                value_290 = value_291
                        if value_290 is not None:
                            raise value_290
            _stmt_stack.append([])
            try:
                value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_450)
                raise _Return(value_450)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd(state, local_t2p_l1317_65ba9e4b78_0, local_t2p_l1318_7602cd944c_1, local_t2p_l1319_8e6c12d567_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_25_9140cfb1fd = True
    with state._heap.frame(state, (local_t2p_l1317_65ba9e4b78_0, local_t2p_l1318_7602cd944c_1, local_t2p_l1319_8e6c12d567_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("fiber")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1320_0e63055124_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1320_0e63055124_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l1320_0e63055124_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1318_7602cd944c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("ctx")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("fiber")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l1320_0e63055124_6
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("context")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1321_25514f801d_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1321_25514f801d_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l1321_25514f801d_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "waterfall"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l1322_756a391089_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l1322_756a391089_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = local_t2p_l1321_25514f801d_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l1322_756a391089_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l1323_d093f98300_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l1323_d093f98300_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l1323_d093f98300_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l1321_25514f801d_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l1322_756a391089_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = "internal/config"
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l1320_0e63055124_6
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(0.0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l1317_65ba9e4b78_0.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l1319_8e6c12d567_2.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            def value_61(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_62 = capture0.get()
                                    value_63 = _Cell(value_62)
                                    value_64 = capture1.get()
                                    value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                                    value_66 = _Cell(value_65)
                                    return value_61(value_63, value_66)
                                return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2556_49767eae24), (state, capture0, capture1,))
                            value_67 = _roots.keep(value_61(value_58, value_60))
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_52, value_53, value_54, value_55, value_56, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _roots.keep(_Vector([value_47, value_51, value_70], 3))
                            local_t2p_l1324_4e4b2a8f03_71 = _roots.bind(_Cell(value_71))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_73 = _roots.keep(local_t2p_l1324_4e4b2a8f03_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
                _roots.operands[0].append(value_77)
                return value_77
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086(state, local_t2p_l1353_bd557e7b70_0, local_t2p_l1354_a2d2b0bb8e_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086, unit_4d89f1d7a209, unit_a0a667bbea49, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_f53eae8086 = True
    with state._heap.frame(state, (local_t2p_l1353_bd557e7b70_0, local_t2p_l1354_a2d2b0bb8e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1354_a2d2b0bb8e_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1355_cc238665f7_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1355_cc238665f7_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = local_t2p_l1355_cc238665f7_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "_updateState"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1356_f950d85c5f_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1356_f950d85c5f_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l1355_cc238665f7_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1356_f950d85c5f_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1357_64ca0be185_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1357_64ca0be185_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l1357_64ca0be185_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l1355_cc238665f7_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1356_f950d85c5f_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = _Cell("")
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(0.0)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l1353_bd557e7b70_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1354_a2d2b0bb8e_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l1354_a2d2b0bb8e_1.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("oldEpoch_25798")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            def value_42(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_43 = capture0.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = capture1.get()
                                    value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                                    value_47 = _Cell(value_46)
                                    value_48 = capture2.get()
                                    value_49 = _Cell(value_48)
                                    return value_42(value_44, value_47, value_49)
                                return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_2630_8393b35385), (state, capture0, capture1, capture2,))
                            value_50 = _roots.keep(value_42(value_32, value_36, value_41))
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_26, value_27, value_28, value_29, value_30, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _roots.keep(_Vector([value_53], 1))
                            local_t2p_l1358_38189c236d_54 = _roots.bind(_Cell(value_54))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = _roots.keep(local_t2p_l1358_38189c236d_54)
                        value_57 = value_56
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l1354_a2d2b0bb8e_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l1353_bd557e7b70_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0):
                    def invoke(argument1):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9(state, capture0, _Cell(argument1))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _Cell(value_66)
                        return value_65(value_67)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9), (state, capture0,))
                value_68 = _roots.keep(value_65(value_64))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314(state, local_t2p_l1391_81777cf70c_0, local_t2p_l1392_2607ed0ebc_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314, unit_7d0fb497d195, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_890a4af314 = True
    with state._heap.frame(state, (local_t2p_l1391_81777cf70c_0, local_t2p_l1392_2607ed0ebc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1392_2607ed0ebc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1392_2607ed0ebc_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l1393_f40d76a80a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1393_f40d76a80a_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l1393_f40d76a80a_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_execute"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1394_5457be2611_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1394_5457be2611_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l1393_f40d76a80a_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1394_5457be2611_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1395_1bd7a035ca_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1395_1bd7a035ca_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1395_1bd7a035ca_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1393_f40d76a80a_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1394_5457be2611_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l1392_2607ed0ebc_1.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("_runner")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_34], 1))
                            local_t2p_l1396_0bf571c5f2_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l1396_0bf571c5f2_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l1392_2607ed0ebc_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l1391_81777cf70c_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        return value_48(value_50)
                    return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1), (state, capture0,))
                value_51 = _roots.keep(value_48(value_47))
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_52)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da(state, local_t2p_l1405_b7bec9590d_0, local_t2p_l1406_76b3f97177_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f12dc68dab1e, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b36c21f4da = True
    with state._heap.frame(state, (local_t2p_l1405_b7bec9590d_0, local_t2p_l1406_76b3f97177_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1406_76b3f97177_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Promise")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l1407_8ae3dcc2cb_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1407_8ae3dcc2cb_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l1407_8ae3dcc2cb_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "resolve"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1408_9f7670c680_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1408_9f7670c680_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l1407_8ae3dcc2cb_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1408_9f7670c680_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1409_8ad94046d1_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1409_8ad94046d1_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1409_8ad94046d1_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1407_8ae3dcc2cb_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1408_9f7670c680_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l1410_94bf5acd57_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l1410_94bf5acd57_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l1406_76b3f97177_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1405_b7bec9590d_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0):
                    def invoke(argument1):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d(state, capture0, _Cell(argument1))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        return value_41(value_43)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_255_109052e58d), (state, capture0,))
                value_44 = _roots.keep(value_41(value_40))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda(state, local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda, unit_5af20307eeeb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_e11e321fda = True
    with state._heap.frame(state, (local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1738_b927b68822_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1738_b927b68822_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l1738_b927b68822_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1737_c8d83a8490_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323(state, capture0, _Cell(argument1))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09(state, local_t2p_l1793_b2f3ee854f_0, local_t2p_l1794_f965f68674_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09, unit_a28d0c353178, unit_ac73ed8aef22, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09 = True
    with state._heap.frame(state, (local_t2p_l1793_b2f3ee854f_0, local_t2p_l1794_f965f68674_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1794_f965f68674_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1794_f965f68674_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("fiber_28889")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("isDisposed")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l1794_f965f68674_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1793_b2f3ee854f_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5(state, capture0, _Cell(argument1))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_288_e5e57c4ff5), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf(state, local_t2p_l1993_5c4acc44af_0, local_t2p_l1994_71b75ba5a0_1, local_t2p_l1995_68253e7ea1_2, local_t2p_l1996_356c446084_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf, unit_065c0f55de4e, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf = True
    with state._heap.frame(state, (local_t2p_l1993_5c4acc44af_0, local_t2p_l1994_71b75ba5a0_1, local_t2p_l1995_68253e7ea1_2, local_t2p_l1996_356c446084_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1996_356c446084_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1996_356c446084_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("inertia")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l1996_356c446084_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1993_5c4acc44af_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1994_71b75ba5a0_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1995_68253e7ea1_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_23(value_26, value_29, value_31)
                    return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_18, value_20, value_22))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0(state, local_t2p_l1997_acde40acd6_0, local_t2p_l1998_b44d98d499_1, local_t2p_l1999_8519d420e3_2, local_t2p_l2000_20f210833c_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0 = True
    with state._heap.frame(state, (local_t2p_l1997_acde40acd6_0, local_t2p_l1998_b44d98d499_1, local_t2p_l1999_8519d420e3_2, local_t2p_l2000_20f210833c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2000_20f210833c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2000_20f210833c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1997_acde40acd6_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1998_b44d98d499_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1999_8519d420e3_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_17(value_20, value_23, value_25)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_103_e973cbc1cf), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_17(value_12, value_14, value_16))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_6, value_10, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139(state, local_t2p_l2033_b77441ff6e_0, local_t2p_l2034_c298b8b38f_1, local_t2p_l2035_adac0e9c46_2, local_t2p_l2036_27cc9f395a_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139, unit_46d50e75275d, unit_978244ecfe9e, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139 = True
    with state._heap.frame(state, (local_t2p_l2033_b77441ff6e_0, local_t2p_l2034_c298b8b38f_1, local_t2p_l2035_adac0e9c46_2, local_t2p_l2036_27cc9f395a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2036_27cc9f395a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l2036_27cc9f395a_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2033_b77441ff6e_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2034_c298b8b38f_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l2035_adac0e9c46_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                                value_24 = _Cell(value_23)
                                value_25 = capture2.get()
                                value_26 = _Cell(value_25)
                                return value_18(value_21, value_24, value_26)
                            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ffc5b0c487), (state, capture0, capture1, capture2,))
                        value_27 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l2036_27cc9f395a_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l2033_b77441ff6e_0.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l2034_c298b8b38f_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l2035_adac0e9c46_2.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        def value_38(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                                value_41 = _Cell(value_40)
                                value_42 = capture1.get()
                                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                                value_44 = _Cell(value_43)
                                value_45 = capture2.get()
                                value_46 = _Cell(value_45)
                                return value_38(value_41, value_44, value_46)
                            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24), (state, capture0, capture1, capture2,))
                        value_47 = _roots.keep(value_38(value_33, value_35, value_37))
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_48)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b(state, local_t2p_l2046_ee3d8f2565_0, local_t2p_l2047_e24c85f04c_1, local_t2p_l2048_d7dbde51e2_2, local_t2p_l2049_64bdd6372b_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b, unit_4d00454b338b, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b = True
    with state._heap.frame(state, (local_t2p_l2046_ee3d8f2565_0, local_t2p_l2047_e24c85f04c_1, local_t2p_l2048_d7dbde51e2_2, local_t2p_l2049_64bdd6372b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2047_e24c85f04c_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("fibers")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l2050_4153e5699b_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l2050_4153e5699b_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l2050_4153e5699b_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "delete"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l2051_e7ca4a2013_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l2051_e7ca4a2013_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l2050_4153e5699b_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2051_e7ca4a2013_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l2052_3fc2f58468_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l2052_3fc2f58468_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l2052_3fc2f58468_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2050_4153e5699b_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2051_e7ca4a2013_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l2049_64bdd6372b_3.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _roots.keep(_Vector([value_32], 1))
                            local_t2p_l2053_417bc2a860_33 = _roots.bind(_Cell(value_33))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l2053_417bc2a860_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l2049_64bdd6372b_3.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2046_ee3d8f2565_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2047_e24c85f04c_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l2048_d7dbde51e2_2.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        return value_48(value_51, value_54, value_56)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6), (state, capture0, capture1, capture2,))
                value_57 = _roots.keep(value_48(value_43, value_45, value_47))
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
