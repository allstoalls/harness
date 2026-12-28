# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_11dde875fe = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_11dde875fe(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, local_t2p_l258_e93f55970c_3, local_t2p_l259_a965fa378c_4, local_t2p_l260_14554628c3_5, local_t2p_l261_2cf8e99793_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_11dde875fe"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_11dde875fe, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_11dde875fe:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_11dde875fe = True
    with state._heap.frame(state, (local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, local_t2p_l258_e93f55970c_3, local_t2p_l259_a965fa378c_4, local_t2p_l260_14554628c3_5, local_t2p_l261_2cf8e99793_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l261_2cf8e99793_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_be10b47749 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_be10b47749(state, local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, local_t2p_l375_d66d67585e_2, local_t2p_l376_fb16f85676_3, local_t2p_l377_3c3776ac74_4, local_t2p_l378_4cbf8bf8ea_5, local_t2p_l379_bc5cb47596_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_be10b47749"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_be10b47749, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_be10b47749:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_be10b47749 = True
    with state._heap.frame(state, (local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, local_t2p_l375_d66d67585e_2, local_t2p_l376_fb16f85676_3, local_t2p_l377_3c3776ac74_4, local_t2p_l378_4cbf8bf8ea_5, local_t2p_l379_bc5cb47596_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l379_bc5cb47596_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l373_fd1ef3ff75_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l374_9ec5c4477e_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l375_d66d67585e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l376_fb16f85676_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l377_3c3776ac74_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l378_4cbf8bf8ea_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_1aae260824799b(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _storage._copy_1aae260824799b(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture3.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture4.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture5.get()
                        value_36 = _Cell(value_35)
                        return value_22(value_25, value_27, value_30, value_32, value_34, value_36)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_142_176de50a30), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_37 = _roots.keep(value_22(value_11, value_13, value_15, value_17, value_19, value_21))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1740_7b1509a8b2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1740_7b1509a8b2(state, local_t2p_l589_4a5b73129b_0, local_t2p_l590_c8a82b8591_1, local_t2p_l591_f4ccb114d8_2, local_t2p_l592_8741627745_3, local_t2p_l593_49880a0aff_4, local_t2p_l594_2eb9e74e20_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1740_7b1509a8b2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1740_7b1509a8b2, unit_a0a667bbea49
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1740_7b1509a8b2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1740_7b1509a8b2 = True
    with state._heap.frame(state, (local_t2p_l589_4a5b73129b_0, local_t2p_l590_c8a82b8591_1, local_t2p_l591_f4ccb114d8_2, local_t2p_l592_8741627745_3, local_t2p_l593_49880a0aff_4, local_t2p_l594_2eb9e74e20_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l589_4a5b73129b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l590_c8a82b8591_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l594_2eb9e74e20_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l591_f4ccb114d8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l592_8741627745_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_fn_17406__56bcac3871(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54(state, local_t2p_l598_9c43c683aa_0, local_t2p_l599_5709d435a3_1, local_t2p_l600_fe6a3b0fe8_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54 = True
    with state._heap.frame(state, (local_t2p_l598_9c43c683aa_0, local_t2p_l599_5709d435a3_1, local_t2p_l600_fe6a3b0fe8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l600_fe6a3b0fe8_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l600_fe6a3b0fe8_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070(state, local_t2p_l604_5c73495b6a_0, local_t2p_l605_f3210bc4db_1, local_t2p_l606_548bfca67e_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_54a1581070 = True
    with state._heap.frame(state, (local_t2p_l604_5c73495b6a_0, local_t2p_l605_f3210bc4db_1, local_t2p_l606_548bfca67e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l606_548bfca67e_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l606_548bfca67e_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l604_5c73495b6a_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l605_f3210bc4db_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_9, value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2227_674bd16e5e = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2227_674bd16e5e(state, local_t2p_l1121_bb05cbfa67_0, local_t2p_l1122_b3c1f89f72_1, local_t2p_l1123_ac5b5e871f_2, local_t2p_l1124_23445257a5_3, local_t2p_l1125_d5b13939e9_4, local_t2p_l1126_0bb08889cf_5, local_t2p_l1127_4f25995696_6, local_t2p_l1128_a1f5f07b7e_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2227_674bd16e5e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2227_674bd16e5e, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2227_674bd16e5e:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2227_674bd16e5e = True
    with state._heap.frame(state, (local_t2p_l1121_bb05cbfa67_0, local_t2p_l1122_b3c1f89f72_1, local_t2p_l1123_ac5b5e871f_2, local_t2p_l1124_23445257a5_3, local_t2p_l1125_d5b13939e9_4, local_t2p_l1126_0bb08889cf_5, local_t2p_l1127_4f25995696_6, local_t2p_l1128_a1f5f07b7e_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1121_bb05cbfa67_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1122_b3c1f89f72_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1123_ac5b5e871f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1124_23445257a5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1128_a1f5f07b7e_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1125_d5b13939e9_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1126_0bb08889cf_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_fn_22278__7b747bb717(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_c596b3c2c2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_22_c596b3c2c2(state, local_t2p_l1143_8eebfb4069_0, local_t2p_l1144_c87b11c899_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_22_c596b3c2c2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_c596b3c2c2, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_c596b3c2c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_c596b3c2c2 = True
    with state._heap.frame(state, (local_t2p_l1143_8eebfb4069_0, local_t2p_l1144_c87b11c899_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1144_c87b11c899_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ctx")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("fiber")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("config")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_4c5c995e0b = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_23_4c5c995e0b(state, local_t2p_l1161_eed74e8b28_0, local_t2p_l1162_e6a8369cc0_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_23_4c5c995e0b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_4c5c995e0b, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_4c5c995e0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_4c5c995e0b = True
    with state._heap.frame(state, (local_t2p_l1161_eed74e8b28_0, local_t2p_l1162_e6a8369cc0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1162_e6a8369cc0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ctx")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("fiber")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("_effectiveConfig")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a8c5e6f565 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_a8c5e6f565(state, local_t2p_l1226_e7e65226d2_0, local_t2p_l1227_ef2c531b43_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_a8c5e6f565"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a8c5e6f565, unit_5af20307eeeb, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a8c5e6f565:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_a8c5e6f565 = True
    with state._heap.frame(state, (local_t2p_l1226_e7e65226d2_0, local_t2p_l1227_ef2c531b43_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1227_ef2c531b43_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1228_8a8582b8d4_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1228_8a8582b8d4_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = "_error"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_7,))
                        local_t2p_l1229_d26f282504_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1229_d26f282504_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l1227_ef2c531b43_1.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("reason_24338")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l1230_61b738fa33_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l1230_61b738fa33_13)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_15 = local_t2p_l1228_8a8582b8d4_5
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1229_d26f282504_8
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l1230_61b738fa33_13
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(True)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_16, value_18, value_20, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_23 = local_t2p_l1230_61b738fa33_13
                        value_24 = value_23
                    value_25 = _roots.keep(value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l1227_ef2c531b43_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1226_e7e65226d2_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0):
                    def invoke(argument1):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_239_62558cbe9c(state, capture0, _Cell(argument1))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        return value_30(value_32)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_239_62558cbe9c, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_239_62558cbe9c), (state, capture0,))
                value_33 = _roots.keep(value_30(value_29))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_34)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529(state, local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529, unit_232313f05355, unit_5bbac5f8a3a6, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529 = True
    with state._heap.frame(state, (local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1266_4b898b4f34_1.get()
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
                        local_t2p_l1267_d33e6ac9cb_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1267_d33e6ac9cb_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l1267_d33e6ac9cb_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "resolve"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1268_099379b84d_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1268_099379b84d_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l1267_d33e6ac9cb_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1268_099379b84d_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1269_3d3f5a42c0_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1269_3d3f5a42c0_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1269_3d3f5a42c0_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1267_d33e6ac9cb_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1268_099379b84d_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l1270_8ea8a6f395_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l1270_8ea8a6f395_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_23, value_25, value_27, value_32)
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
                value_37 = local_t2p_l1266_4b898b4f34_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1265_ed8f8ec145_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0):
                    def invoke(argument1):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f(state, capture0, _Cell(argument1))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        return value_41(value_43)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234(state, local_t2p_l1309_270e541cf8_0, local_t2p_l1310_3613d8cd44_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234, unit_51fda80c043a, unit_5af20307eeeb, unit_8bbb157562b1, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_4fe1261234 = True
    with state._heap.frame(state, (local_t2p_l1309_270e541cf8_0, local_t2p_l1310_3613d8cd44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1310_3613d8cd44_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1311_97e8d11cca_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1311_97e8d11cca_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = "committed"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_7,))
                        local_t2p_l1312_27ee713011_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1312_27ee713011_8)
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
                                    value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_10)
                                    local_t2p_l1313_2e9ecc8816_10 = value_10
                                    _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_10)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_12 = local_t2p_l1313_2e9ecc8816_10
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = local_t2p_l1310_3613d8cd44_1.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell("_store")
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCopyDataProperties_3801_59c5324736(state, value_13, value_20)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_22 = local_t2p_l1313_2e9ecc8816_10
                                value_23 = value_22
                            local_t2p_l1314_037bf3f312_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l1314_037bf3f312_23)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_25 = local_t2p_l1311_97e8d11cca_5
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l1312_27ee713011_8
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l1314_037bf3f312_23
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(True)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_26, value_28, value_30, value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = local_t2p_l1314_037bf3f312_23
                        value_34 = value_33
                    value_35 = _roots.keep(value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l1310_3613d8cd44_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l1309_270e541cf8_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0):
                    def invoke(argument1):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_239_6adebcb800(state, capture0, _Cell(argument1))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        return value_40(value_42)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_239_6adebcb800, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_239_6adebcb800), (state, capture0,))
                value_43 = _roots.keep(value_40(value_39))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_44)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_2fc7ea3fd1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_2fc7ea3fd1(state, local_t2p_l1351_23c3010850_0, local_t2p_l1352_e7558644dc_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_2fc7ea3fd1"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_2fc7ea3fd1, unit_514c3ba0a3be, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_2fc7ea3fd1:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_2fc7ea3fd1 = True
    with state._heap.frame(state, (local_t2p_l1351_23c3010850_0, local_t2p_l1352_e7558644dc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1352_e7558644dc_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1353_bd557e7b70_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1353_bd557e7b70_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = "committed"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_7,))
                        local_t2p_l1354_a2d2b0bb8e_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1354_a2d2b0bb8e_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = _Cell("undefined")
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(True)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l1355_cc238665f7_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1355_cc238665f7_12)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_14 = local_t2p_l1353_bd557e7b70_5
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1354_a2d2b0bb8e_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1355_cc238665f7_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l1355_cc238665f7_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l1352_e7558644dc_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1351_23c3010850_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_248_b29b62cd00(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_248_b29b62cd00, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_248_b29b62cd00), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_916460433f = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_916460433f(state, local_t2p_l1370_e51ccdc48c_0, local_t2p_l1371_3aa010e72e_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_916460433f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_916460433f, unit_2f3b6f3333d2, unit_60fbd6d9aa40, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_916460433f:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_916460433f = True
    with state._heap.frame(state, (local_t2p_l1370_e51ccdc48c_0, local_t2p_l1371_3aa010e72e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1371_3aa010e72e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1371_3aa010e72e_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1370_e51ccdc48c_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_248_a79d4232c3(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_248_a79d4232c3, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_248_a79d4232c3), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1371_3aa010e72e_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1370_e51ccdc48c_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_88fe63f54a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_253_88fe63f54a(state, local_t2p_l1459_5bea5bb229_0, local_t2p_l1460_7bb92ece33_1, local_t2p_l1461_aebc4dd60f_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_253_88fe63f54a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_88fe63f54a, unit_065c0f55de4e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_88fe63f54a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_88fe63f54a = True
    with state._heap.frame(state, (local_t2p_l1459_5bea5bb229_0, local_t2p_l1460_7bb92ece33_1, local_t2p_l1461_aebc4dd60f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1461_aebc4dd60f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1461_aebc4dd60f_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:25404:25408:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l1461_aebc4dd60f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1459_5bea5bb229_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1460_7bb92ece33_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_253_887dc972ed), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e(state, local_t2p_l1562_371ed14b4b_0, local_t2p_l1563_0b31a137e5_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e = True
    with state._heap.frame(state, (local_t2p_l1562_371ed14b4b_0, local_t2p_l1563_0b31a137e5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1563_0b31a137e5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1563_0b31a137e5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e(state, local_t2p_l1625_475a7b3033_0, local_t2p_l1626_4b7331ba58_1, local_t2p_l1627_840b758a66_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e, unit_46d50e75275d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_8999ac2e0e = True
    with state._heap.frame(state, (local_t2p_l1625_475a7b3033_0, local_t2p_l1626_4b7331ba58_1, local_t2p_l1627_840b758a66_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1626_4b7331ba58_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1627_840b758a66_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1628_92e2eb1007_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1628_92e2eb1007_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l1628_92e2eb1007_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l1625_475a7b3033_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            def value_16(capture0):
                                def invoke(argument1):
                                    return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653(state, capture0, _Cell(argument1))
                                def clone():
                                    value_17 = capture0.get()
                                    value_18 = _Cell(value_17)
                                    return value_16(value_18)
                                return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_267_10fb3e6653), (state, capture0,))
                            value_19 = _roots.keep(value_16(value_15))
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_13, value_20)
                            _stmt_stack[-1].append(value_21)
                            raise _Return(value_21)
                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_11.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l1629_225115dc4e_21 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l1628_92e2eb1007_8
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l1629_225115dc4e_21.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_24, value_26)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_28 = local_t2p_l1628_92e2eb1007_8
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    raise _Return(value_30)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_7179a73484 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_7179a73484(state, local_t2p_l1842_ea6b8f385e_0, local_t2p_l1843_a2928fea3d_1, local_t2p_l1844_94b0f3c920_2, local_t2p_l1845_fb27d92f6e_3, local_t2p_l1846_c34a4e86d0_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_7179a73484"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_7179a73484, unit_5bbac5f8a3a6, unit_a28d0c353178, unit_cb6cd422308a, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_7179a73484:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_7179a73484 = True
    with state._heap.frame(state, (local_t2p_l1842_ea6b8f385e_0, local_t2p_l1843_a2928fea3d_1, local_t2p_l1844_94b0f3c920_2, local_t2p_l1845_fb27d92f6e_3, local_t2p_l1846_c34a4e86d0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1846_c34a4e86d0_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1846_c34a4e86d0_4.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1842_ea6b8f385e_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l1843_a2928fea3d_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1844_94b0f3c920_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1845_fb27d92f6e_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _storage._copy_1aae260824799b(value_22, True)
                                value_24 = _Cell(value_23)
                                value_25 = capture1.get()
                                value_26 = _storage._copy_1aae260824799b(value_25, True)
                                value_27 = _Cell(value_26)
                                value_28 = capture2.get()
                                value_29 = _Cell(value_28)
                                value_30 = capture3.get()
                                value_31 = _Cell(value_30)
                                return value_21(value_24, value_27, value_29, value_31)
                            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_980_b6e08ec553), (state, capture0, capture1, capture2, capture3,))
                        value_32 = _roots.keep(value_21(value_14, value_16, value_18, value_20))
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_33)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_35 = local_t2p_l1846_c34a4e86d0_4.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l1842_ea6b8f385e_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l1843_a2928fea3d_1.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1844_94b0f3c920_2.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1845_fb27d92f6e_3.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _storage._copy_1aae260824799b(value_46, True)
                                value_48 = _Cell(value_47)
                                value_49 = capture1.get()
                                value_50 = _storage._copy_1aae260824799b(value_49, True)
                                value_51 = _Cell(value_50)
                                value_52 = capture2.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture3.get()
                                value_55 = _Cell(value_54)
                                return value_45(value_48, value_51, value_53, value_55)
                            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20), (state, capture0, capture1, capture2, capture3,))
                        value_56 = _roots.keep(value_45(value_38, value_40, value_42, value_44))
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_57)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359(state, local_t2p_l1884_e2935acd67_0, local_t2p_l1885_76ecdb8310_1, local_t2p_l1886_7ac3c057ab_2, local_t2p_l1887_e8d24eeff2_3, local_t2p_l1888_4a70e2bfc5_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359, unit_7d0fb497d195, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_8f6cec4359 = True
    with state._heap.frame(state, (local_t2p_l1884_e2935acd67_0, local_t2p_l1885_76ecdb8310_1, local_t2p_l1886_7ac3c057ab_2, local_t2p_l1887_e8d24eeff2_3, local_t2p_l1888_4a70e2bfc5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1888_4a70e2bfc5_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1888_4a70e2bfc5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("inertia")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l1888_4a70e2bfc5_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1884_e2935acd67_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1885_76ecdb8310_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1886_7ac3c057ab_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1887_e8d24eeff2_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_980_8fe7a29d22(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _storage._copy_1aae260824799b(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _storage._copy_1aae260824799b(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture2.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture3.get()
                        value_41 = _Cell(value_40)
                        return value_31(value_34, value_37, value_39, value_41)
                    return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_980_8fe7a29d22, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_980_8fe7a29d22), (state, capture0, capture1, capture2, capture3,))
                value_42 = _roots.keep(value_31(value_24, value_26, value_28, value_30))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_43)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_0689704618 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_0689704618(state, local_t2p_l1928_f233828936_0, local_t2p_l1929_4085aa7148_1, local_t2p_l1930_d101fcf8e2_2, local_t2p_l1931_a8be34675c_3, local_t2p_l1932_807f741944_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_0689704618"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_0689704618, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_0689704618:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_0689704618 = True
    with state._heap.frame(state, (local_t2p_l1928_f233828936_0, local_t2p_l1929_4085aa7148_1, local_t2p_l1930_d101fcf8e2_2, local_t2p_l1931_a8be34675c_3, local_t2p_l1932_807f741944_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1932_807f741944_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1928_f233828936_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1929_4085aa7148_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1930_d101fcf8e2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1931_a8be34675c_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_980_89b67f0113(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_1aae260824799b(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_1aae260824799b(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture3.get()
                        value_26 = _Cell(value_25)
                        return value_16(value_19, value_22, value_24, value_26)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_980_89b67f0113, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_980_89b67f0113), (state, capture0, capture1, capture2, capture3,))
                value_27 = _roots.keep(value_16(value_9, value_11, value_13, value_15))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456(state, local_t2p_l2016_ca709060e8_0, local_t2p_l2017_f3861869a8_1, local_t2p_l2018_b7ee36701f_2, local_t2p_l2019_15fb981a03_3, local_t2p_l2020_a4e788f130_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456 = True
    with state._heap.frame(state, (local_t2p_l2016_ca709060e8_0, local_t2p_l2017_f3861869a8_1, local_t2p_l2018_b7ee36701f_2, local_t2p_l2019_15fb981a03_3, local_t2p_l2020_a4e788f130_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2016_ca709060e8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2020_a4e788f130_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2017_f3861869a8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2018_b7ee36701f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_fn_12425__1bfceebb0d(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_6685_8fd4569a38 = False
def fn_vendor_cordis_src_fiber_ts_t2p_ctor_6685_8fd4569a38(state, local_t2p_l2036_27cc9f395a_0, local_t2p_l2037_9cbfb3c1ef_1, local_t2p_l2038_28969877e9_2, local_t2p_l2039_f8881fe749_3, local_t2p_l2040_d7a048bb7f_4, local_t2p_l2041_07167ea18e_5, local_t2p_l2042_9a17d679af_6, local_t2p_l2043_6d6c4dfcc7_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_ctor_6685_8fd4569a38"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_6685_8fd4569a38, unit_232313f05355, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_5af20307eeeb, unit_5b13a77dc822, unit_5bbac5f8a3a6, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_adc6ddd27694, unit_c5fed1039dd5, unit_cb6cd422308a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_6685_8fd4569a38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_6685_8fd4569a38 = True
    with state._heap.frame(state, (local_t2p_l2036_27cc9f395a_0, local_t2p_l2037_9cbfb3c1ef_1, local_t2p_l2038_28969877e9_2, local_t2p_l2039_f8881fe749_3, local_t2p_l2040_d7a048bb7f_4, local_t2p_l2041_07167ea18e_5, local_t2p_l2042_9a17d679af_6, local_t2p_l2043_6d6c4dfcc7_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("parent")
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2038_28969877e9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSet_43334____7ecbd33876(state, value_10, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("inject")
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2040_d7a048bb7f_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSet_43334____7ecbd33876(state, value_16, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("runtime")
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2041_07167ea18e_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSet_43334____7ecbd33876(state, value_22, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("uid")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_28, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("ctx")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_34, value_35, value_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("config")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_40, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("state")
                _stmt_stack[-1].append(value_47)
                value_48 = 0.0
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_48,))
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_46, value_47, value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("dispose")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_53, value_54, value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("committed")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_59, value_60, value_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("provisions")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("Set")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                with _roots.heap.scope_context:
                    try:
                        value_71 = _Vector([], 0)
                        local_t2p_l2044_452e0118f2_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l2044_452e0118f2_71)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_70, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_65, value_66, value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("inertia")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_80, value_81, value_83)
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("_hooks")
                _stmt_stack[-1].append(value_87)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_88 = _Cell("Object")
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(True)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_88, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l2045_ad1b40c91f_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l2045_ad1b40c91f_90)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_92 = local_t2p_l2045_ad1b40c91f_90
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = "create"
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_94,))
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_93, value_96)
                        _stmt_stack[-1].append(value_97)
                        local_t2p_l2046_ee3d8f2565_97 = value_97
                        _roots.scopes[-1].append(local_t2p_l2046_ee3d8f2565_97)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = local_t2p_l2045_ad1b40c91f_90
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l2046_ee3d8f2565_97
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_100, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l2047_e24c85f04c_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l2047_e24c85f04c_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_105 = local_t2p_l2047_e24c85f04c_103
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = local_t2p_l2045_ad1b40c91f_90
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = local_t2p_l2046_ee3d8f2565_97
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    with _roots.heap.scope_context:
                        try:
                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                            value_112 = _Cell(value_111)
                            value_113 = _Vector([value_112], 1)
                            local_t2p_l2048_d7dbde51e2_113 = _roots.bind(_Cell(value_113))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = _roots.keep(local_t2p_l2048_d7dbde51e2_113)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_106, value_108, value_110, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = value_118
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_86, value_87, value_120)
            except (_Return, _Thrown) as _stmt_error:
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
                value_122 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell("_disposables")
                _stmt_stack[-1].append(value_124)
                value_125 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("DisposableList")
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("DisposableList")
                _stmt_stack[-1].append(value_128)
                value_129 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_126, value_127, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                with _roots.heap.scope_context:
                    try:
                        value_131 = _Vector([], 0)
                        local_t2p_l2049_64bdd6372b_131 = _roots.bind(_Cell(value_131))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_133 = _roots.keep(local_t2p_l2049_64bdd6372b_131)
                    value_134 = value_133
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91828____d6f788bcf1(state, value_130, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_123, value_124, value_137)
            except (_Return, _Thrown) as _stmt_error:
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
                value_139 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("context")
                _stmt_stack[-1].append(value_141)
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_140, value_141, value_143)
            except (_Return, _Thrown) as _stmt_error:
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
                value_145 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("_error")
                _stmt_stack[-1].append(value_147)
                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_146, value_147, value_149)
            except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("_revision")
                _stmt_stack[-1].append(value_153)
                value_154 = 0.0
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_154,))
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_152, value_153, value_156)
            except (_Return, _Thrown) as _stmt_error:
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
                value_158 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("_configRevision")
                _stmt_stack[-1].append(value_160)
                value_161 = 0.0
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_161,))
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_159, value_160, value_163)
            except (_Return, _Thrown) as _stmt_error:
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
                value_165 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell("_effectiveConfig")
                _stmt_stack[-1].append(value_167)
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_166, value_167, value_169)
            except (_Return, _Thrown) as _stmt_error:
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
                value_171 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("_runner")
                _stmt_stack[-1].append(value_173)
                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_172, value_173, value_175)
            except (_Return, _Thrown) as _stmt_error:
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
                value_177 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("_store")
                _stmt_stack[-1].append(value_179)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_180 = _Cell("Object")
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(True)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_180, value_181)
                        _stmt_stack[-1].append(value_182)
                        local_t2p_l2050_4153e5699b_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l2050_4153e5699b_182)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_184 = local_t2p_l2050_4153e5699b_182
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = "create"
                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_186,))
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_185, value_188)
                        _stmt_stack[-1].append(value_189)
                        local_t2p_l2051_e7ca4a2013_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l2051_e7ca4a2013_189)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_191 = local_t2p_l2050_4153e5699b_182
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = local_t2p_l2051_e7ca4a2013_189
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_192, value_194)
                        _stmt_stack[-1].append(value_195)
                        local_t2p_l2052_3fc2f58468_195 = value_195
                        _roots.scopes[-1].append(local_t2p_l2052_3fc2f58468_195)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_197 = local_t2p_l2052_3fc2f58468_195
                    value_198 = _Cell(value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = local_t2p_l2050_4153e5699b_182
                    value_200 = _Cell(value_199)
                    _stmt_stack[-1].append(value_200)
                    value_201 = local_t2p_l2051_e7ca4a2013_189
                    value_202 = _Cell(value_201)
                    _stmt_stack[-1].append(value_202)
                    with _roots.heap.scope_context:
                        try:
                            value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                            value_204 = _Cell(value_203)
                            value_205 = _Vector([value_204], 1)
                            local_t2p_l2053_417bc2a860_205 = _roots.bind(_Cell(value_205))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_207 = _roots.keep(local_t2p_l2053_417bc2a860_205)
                        value_208 = value_207
                    value_209 = _Cell(value_208)
                    _stmt_stack[-1].append(value_209)
                    value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_198, value_200, value_202, value_209)
                    _stmt_stack[-1].append(value_210)
                    value_211 = value_210
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_178, value_179, value_212)
            except (_Return, _Thrown) as _stmt_error:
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
                value_214 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell("_release")
                _stmt_stack[-1].append(value_216)
                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_215, value_216, value_218)
            except (_Return, _Thrown) as _stmt_error:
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
                value_220 = _Cell("collect")
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(False)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_220, value_221)
                _stmt_stack[-1].append(value_222)
                local_t2p_l2054_6957ba8b43_222 = value_222
                _roots.scopes[-1].append(local_t2p_l2054_6957ba8b43_222)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_224 = local_t2p_l2037_9cbfb3c1ef_1.get()
                        local_t2p_l2055_903339b70d_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l2055_903339b70d_224)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_226 = "config"
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_226,))
                        local_t2p_l2056_5152425bb9_227 = value_227
                        _roots.scopes[-1].append(local_t2p_l2056_5152425bb9_227)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_229 = local_t2p_l2039_f8881fe749_3.get()
                            local_t2p_l2057_144e9cf091_229 = value_229
                            _roots.scopes[-1].append(local_t2p_l2057_144e9cf091_229)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_231 = local_t2p_l2055_903339b70d_224
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = local_t2p_l2056_5152425bb9_227
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = local_t2p_l2057_144e9cf091_229
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(True)
                            _stmt_stack[-1].append(value_237)
                            value_238 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_232, value_234, value_236, value_237)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_239 = local_t2p_l2057_144e9cf091_229
                        value_240 = value_239
                    value_241 = _roots.keep(value_240)
            except (_Return, _Thrown) as _stmt_error:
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
                value_242 = local_t2p_l2054_6957ba8b43_222
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell("collect")
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(1.0)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell("")
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell(False)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(True)
                _stmt_stack[-1].append(value_248)
                value_249 = local_t2p_l2036_27cc9f395a_0.get()
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                def value_253(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_8844_9162fb6125(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_254 = capture0.get()
                        value_255 = _Cell(value_254)
                        value_256 = capture1.get()
                        value_257 = _storage._copy_1aae260824799b(value_256, True)
                        value_258 = _Cell(value_257)
                        return value_253(value_255, value_258)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_8844_9162fb6125, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_8844_9162fb6125), (state, capture0, capture1,))
                value_259 = _roots.keep(value_253(value_250, value_252))
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_244, value_245, value_246, value_247, value_248, value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_243, value_262)
            except (_Return, _Thrown) as _stmt_error:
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
                value_264 = local_t2p_l2041_07167ea18e_5.get()
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_265)
                if value_266:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_267 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2058_19d22b17ee_267 = value_267
                                _roots.scopes[-1].append(local_t2p_l2058_19d22b17ee_267)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_269 = "uid"
                                value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_269,))
                                local_t2p_l2059_8a28fed5bd_270 = value_270
                                _roots.scopes[-1].append(local_t2p_l2059_8a28fed5bd_270)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_272 = local_t2p_l2038_28969877e9_2.get()
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = _Cell(value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell("registry")
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_273, value_274)
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = _Cell(value_275)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = _Cell("counter")
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_276, value_277)
                                    _stmt_stack[-1].append(value_278)
                                    local_t2p_l2060_27627d0809_278 = value_278
                                    _roots.scopes[-1].append(local_t2p_l2060_27627d0809_278)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_280 = local_t2p_l2058_19d22b17ee_267
                                    value_281 = _Cell(value_280)
                                    _stmt_stack[-1].append(value_281)
                                    value_282 = local_t2p_l2059_8a28fed5bd_270
                                    value_283 = _Cell(value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = local_t2p_l2060_27627d0809_278
                                    value_285 = _Cell(value_284)
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = _Cell(True)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_281, value_283, value_285, value_286)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_288 = local_t2p_l2060_27627d0809_278
                                value_289 = value_288
                            value_290 = _roots.keep(value_289)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_291 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2061_8bd6a5e5f5_291 = value_291
                                _roots.scopes[-1].append(local_t2p_l2061_8bd6a5e5f5_291)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_293 = "ctx"
                                value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_293,))
                                local_t2p_l2062_97c7cb64ef_294 = value_294
                                _roots.scopes[-1].append(local_t2p_l2062_97c7cb64ef_294)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_296 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                            local_t2p_l2063_eb7db15486_296 = _roots.bind(_Cell(value_296))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_298 = "context"
                                            value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_298,))
                                            local_t2p_l2064_4787004fb5_299 = _roots.bind(_Cell(value_299))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_301():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_302 = local_t2p_l2038_28969877e9_2.get()
                                                            local_t2p_l2065_f818bd569b_302 = value_302
                                                            _roots.scopes[-1].append(local_t2p_l2065_f818bd569b_302)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_304 = local_t2p_l2065_f818bd569b_302
                                                            value_305 = _Cell(value_304)
                                                            _stmt_stack[-1].append(value_305)
                                                            value_306 = "extend"
                                                            value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_306,))
                                                            _stmt_stack[-1].append(value_307)
                                                            value_308 = _Cell(value_307)
                                                            _stmt_stack[-1].append(value_308)
                                                            value_309 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_305, value_308)
                                                            _stmt_stack[-1].append(value_309)
                                                            local_t2p_l2066_d5a66c5a64_309 = value_309
                                                            _roots.scopes[-1].append(local_t2p_l2066_d5a66c5a64_309)
                                                        with _roots.heap.statement_context:
                                                            value_311 = local_t2p_l2065_f818bd569b_302
                                                            value_312 = _Cell(value_311)
                                                            _stmt_stack[-1].append(value_312)
                                                            value_313 = local_t2p_l2066_d5a66c5a64_309
                                                            value_314 = _Cell(value_313)
                                                            _stmt_stack[-1].append(value_314)
                                                            value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_312, value_314)
                                                            _stmt_stack[-1].append(value_315)
                                                            local_t2p_l2067_d8eca857ac_315 = value_315
                                                            _roots.scopes[-1].append(local_t2p_l2067_d8eca857ac_315)
                                                        value_317 = local_t2p_l2067_d8eca857ac_315
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = local_t2p_l2065_f818bd569b_302
                                                        value_320 = _Cell(value_319)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = local_t2p_l2066_d5a66c5a64_309
                                                        value_322 = _Cell(value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_323 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                                        _stmt_stack[-1].append(value_323)
                                                                        local_t2p_l2068_5377bab668_323 = value_323
                                                                        _roots.scopes[-1].append(local_t2p_l2068_5377bab668_323)
                                                                    with _roots.heap.statement_context:
                                                                        value_325 = local_t2p_l2068_5377bab668_323
                                                                        value_326 = _Cell(value_325)
                                                                        _stmt_stack[-1].append(value_326)
                                                                        value_327 = _Cell("fiber")
                                                                        _stmt_stack[-1].append(value_327)
                                                                        value_328 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                                                        _stmt_stack[-1].append(value_328)
                                                                        value_329 = _Cell(value_328)
                                                                        _stmt_stack[-1].append(value_329)
                                                                        value_330 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_326, value_327, value_329)
                                                                    value_331 = local_t2p_l2068_5377bab668_323
                                                                    value_332 = value_331
                                                                value_333 = _Cell(value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                value_334 = _roots.keep(_Vector([value_333], 1))
                                                                local_t2p_l2069_8a3b829e20_334 = _roots.bind(_Cell(value_334))
                                                            value_336 = _roots.keep(local_t2p_l2069_8a3b829e20_334)
                                                            value_337 = value_336
                                                        value_338 = _Cell(value_337)
                                                        _stmt_stack[-1].append(value_338)
                                                        value_339 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_318, value_320, value_322, value_338)
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = value_339
                                                    local_t2p_l2070_dfad6d69bb_340 = value_340
                                                    _roots.scopes[-1].append(local_t2p_l2070_dfad6d69bb_340)
                                                _stmt_stack.append([])
                                                try:
                                                    value_342 = local_t2p_l2063_eb7db15486_296.get()
                                                    _stmt_stack[-1].append(value_342)
                                                    value_343 = _Cell(value_342)
                                                    _stmt_stack[-1].append(value_343)
                                                    value_344 = local_t2p_l2064_4787004fb5_299.get()
                                                    _stmt_stack[-1].append(value_344)
                                                    value_345 = _Cell(value_344)
                                                    _stmt_stack[-1].append(value_345)
                                                    value_346 = local_t2p_l2070_dfad6d69bb_340
                                                    value_347 = _Cell(value_346)
                                                    _stmt_stack[-1].append(value_347)
                                                    value_348 = _Cell(True)
                                                    _stmt_stack[-1].append(value_348)
                                                    value_349 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_343, value_345, value_347, value_348)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_350 = local_t2p_l2070_dfad6d69bb_340
                                                value_351 = value_350
                                            return value_351
                                        value_352 = _roots.keep(value_301())
                                        value_353 = value_352
                                    local_t2p_l2071_b6da5a1728_353 = value_353
                                    _roots.scopes[-1].append(local_t2p_l2071_b6da5a1728_353)
                                _stmt_stack.append([])
                                try:
                                    value_355 = local_t2p_l2061_8bd6a5e5f5_291
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = local_t2p_l2062_97c7cb64ef_294
                                    value_358 = _Cell(value_357)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = local_t2p_l2071_b6da5a1728_353
                                    value_360 = _Cell(value_359)
                                    _stmt_stack[-1].append(value_360)
                                    value_361 = _Cell(True)
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_356, value_358, value_360, value_361)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_363 = local_t2p_l2071_b6da5a1728_353
                                value_364 = value_363
                            value_365 = _roots.keep(value_364)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_366 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2072_1a51a01082_366 = value_366
                                _roots.scopes[-1].append(local_t2p_l2072_1a51a01082_366)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_368 = "_runner"
                                value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_368,))
                                local_t2p_l2073_d9ae32f1cd_369 = value_369
                                _roots.scopes[-1].append(local_t2p_l2073_d9ae32f1cd_369)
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
                                            value_371 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_371)
                                            local_t2p_l2074_aa09c032c7_371 = value_371
                                            _roots.scopes[-1].append(local_t2p_l2074_aa09c032c7_371)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_373 = local_t2p_l2074_aa09c032c7_371
                                            value_374 = _Cell(value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = _Cell("epoch")
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6446_4f9dc630eb.get()
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = _Cell(value_376)
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = _Cell("INACTIVE")
                                            _stmt_stack[-1].append(value_378)
                                            value_379 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_377, value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_380 = _Cell(value_379)
                                            _stmt_stack[-1].append(value_380)
                                            value_381 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_374, value_375, value_380)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_382 = local_t2p_l2074_aa09c032c7_371
                                            value_383 = _Cell(value_382)
                                            _stmt_stack[-1].append(value_383)
                                            value_384 = _Cell("getOuterStack")
                                            _stmt_stack[-1].append(value_384)
                                            value_385 = local_t2p_l2042_9a17d679af_6.get()
                                            _stmt_stack[-1].append(value_385)
                                            value_386 = _Cell(value_385)
                                            _stmt_stack[-1].append(value_386)
                                            value_387 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_383, value_384, value_386)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_388 = local_t2p_l2074_aa09c032c7_371
                                            value_389 = _Cell(value_388)
                                            _stmt_stack[-1].append(value_389)
                                            value_390 = _Cell("execute")
                                            _stmt_stack[-1].append(value_390)
                                            value_391 = _Cell("execute")
                                            _stmt_stack[-1].append(value_391)
                                            value_392 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = _Cell("")
                                            _stmt_stack[-1].append(value_393)
                                            value_394 = _Cell(True)
                                            _stmt_stack[-1].append(value_394)
                                            value_395 = _Cell(True)
                                            _stmt_stack[-1].append(value_395)
                                            value_396 = local_t2p_l2036_27cc9f395a_0.get()
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = _Cell(value_396)
                                            _stmt_stack[-1].append(value_397)
                                            value_398 = local_t2p_l2041_07167ea18e_5.get()
                                            _stmt_stack[-1].append(value_398)
                                            value_399 = _Cell(value_398)
                                            _stmt_stack[-1].append(value_399)
                                            def value_400(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_401 = capture0.get()
                                                    value_402 = _Cell(value_401)
                                                    value_403 = capture1.get()
                                                    value_404 = _storage._copy_1aae260824799b(value_403, True)
                                                    value_405 = _Cell(value_404)
                                                    return value_400(value_402, value_405)
                                                return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf), (state, capture0, capture1,))
                                            value_406 = _roots.keep(value_400(value_397, value_399))
                                            value_407 = _Cell(value_406)
                                            _stmt_stack[-1].append(value_407)
                                            value_408 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_391, value_392, value_393, value_394, value_395, value_407)
                                            _stmt_stack[-1].append(value_408)
                                            value_409 = _Cell(value_408)
                                            _stmt_stack[-1].append(value_409)
                                            value_410 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_389, value_390, value_409)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_411 = local_t2p_l2074_aa09c032c7_371
                                            value_412 = _Cell(value_411)
                                            _stmt_stack[-1].append(value_412)
                                            value_413 = _Cell("collect")
                                            _stmt_stack[-1].append(value_413)
                                            value_414 = local_t2p_l2054_6957ba8b43_222
                                            value_415 = _Cell(value_414)
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_415)
                                            _stmt_stack[-1].append(value_416)
                                            value_417 = _Cell(value_416)
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_412, value_413, value_417)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_419 = local_t2p_l2074_aa09c032c7_371
                                        value_420 = value_419
                                    local_t2p_l2075_a1551d4a7a_420 = value_420
                                    _roots.scopes[-1].append(local_t2p_l2075_a1551d4a7a_420)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_422 = local_t2p_l2072_1a51a01082_366
                                    value_423 = _Cell(value_422)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = local_t2p_l2073_d9ae32f1cd_369
                                    value_425 = _Cell(value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = local_t2p_l2075_a1551d4a7a_420
                                    value_427 = _Cell(value_426)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = _Cell(True)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_423, value_425, value_427, value_428)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_430 = local_t2p_l2075_a1551d4a7a_420
                                value_431 = value_430
                            value_432 = _roots.keep(value_431)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_433 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2076_9111a9729a_433 = value_433
                                _roots.scopes[-1].append(local_t2p_l2076_9111a9729a_433)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_435 = "dispose"
                                value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_435,))
                                local_t2p_l2077_098d73c45b_436 = value_436
                                _roots.scopes[-1].append(local_t2p_l2077_098d73c45b_436)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_438 = local_t2p_l2038_28969877e9_2.get()
                                            _stmt_stack[-1].append(value_438)
                                            value_439 = _Cell(value_438)
                                            _stmt_stack[-1].append(value_439)
                                            value_440 = _Cell("fiber")
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_439, value_440)
                                            _stmt_stack[-1].append(value_441)
                                            local_t2p_l2078_8b5896a18e_441 = value_441
                                            _roots.scopes[-1].append(local_t2p_l2078_8b5896a18e_441)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_443 = local_t2p_l2078_8b5896a18e_441
                                            value_444 = _Cell(value_443)
                                            _stmt_stack[-1].append(value_444)
                                            value_445 = "effect"
                                            value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_445,))
                                            _stmt_stack[-1].append(value_446)
                                            value_447 = _Cell(value_446)
                                            _stmt_stack[-1].append(value_447)
                                            value_448 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_444, value_447)
                                            _stmt_stack[-1].append(value_448)
                                            local_t2p_l2079_8512047026_448 = value_448
                                            _roots.scopes[-1].append(local_t2p_l2079_8512047026_448)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_450 = local_t2p_l2078_8b5896a18e_441
                                            value_451 = _Cell(value_450)
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = local_t2p_l2079_8512047026_448
                                            value_453 = _Cell(value_452)
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_451, value_453)
                                            _stmt_stack[-1].append(value_454)
                                            local_t2p_l2080_34b6c3a29c_454 = value_454
                                            _roots.scopes[-1].append(local_t2p_l2080_34b6c3a29c_454)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_456 = local_t2p_l2080_34b6c3a29c_454
                                        value_457 = _Cell(value_456)
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = local_t2p_l2078_8b5896a18e_441
                                        value_459 = _Cell(value_458)
                                        _stmt_stack[-1].append(value_459)
                                        value_460 = local_t2p_l2079_8512047026_448
                                        value_461 = _Cell(value_460)
                                        _stmt_stack[-1].append(value_461)
                                        def value_462():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_463 = _Cell("")
                                                    _stmt_stack[-1].append(value_463)
                                                    value_464 = _Cell(0.0)
                                                    _stmt_stack[-1].append(value_464)
                                                    value_465 = _Cell("")
                                                    _stmt_stack[-1].append(value_465)
                                                    value_466 = _Cell(False)
                                                    _stmt_stack[-1].append(value_466)
                                                    value_467 = _Cell(True)
                                                    _stmt_stack[-1].append(value_467)
                                                    value_468 = local_t2p_l2036_27cc9f395a_0.get()
                                                    _stmt_stack[-1].append(value_468)
                                                    value_469 = _Cell(value_468)
                                                    _stmt_stack[-1].append(value_469)
                                                    value_470 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                                    _stmt_stack[-1].append(value_470)
                                                    value_471 = _Cell(value_470)
                                                    _stmt_stack[-1].append(value_471)
                                                    value_472 = local_t2p_l2041_07167ea18e_5.get()
                                                    _stmt_stack[-1].append(value_472)
                                                    value_473 = _Cell(value_472)
                                                    _stmt_stack[-1].append(value_473)
                                                    def value_474(capture0, capture1, capture2):
                                                        def invoke(argument3, argument4, argument5, argument6):
                                                            return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                        def clone():
                                                            value_475 = capture0.get()
                                                            value_476 = _Cell(value_475)
                                                            value_477 = capture1.get()
                                                            value_478 = _storage._copy_1aae260824799b(value_477, True)
                                                            value_479 = _Cell(value_478)
                                                            value_480 = capture2.get()
                                                            value_481 = _storage._copy_1aae260824799b(value_480, True)
                                                            value_482 = _Cell(value_481)
                                                            return value_474(value_476, value_479, value_482)
                                                        return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_call_9732_a92dd05ded), (state, capture0, capture1, capture2,))
                                                    value_483 = _roots.keep(value_474(value_469, value_471, value_473))
                                                    value_484 = _Cell(value_483)
                                                    _stmt_stack[-1].append(value_484)
                                                    value_485 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_463, value_464, value_465, value_466, value_467, value_484)
                                                    _stmt_stack[-1].append(value_485)
                                                    value_486 = _Cell(value_485)
                                                    _stmt_stack[-1].append(value_486)
                                                    value_487 = "ctx.plugin()"
                                                    value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_487,))
                                                    _stmt_stack[-1].append(value_488)
                                                    value_489 = _Cell(value_488)
                                                    _stmt_stack[-1].append(value_489)
                                                    value_490 = _roots.keep(_Vector([value_486, value_489], 2))
                                                    local_t2p_l2081_91e746e817_490 = _roots.bind(_Cell(value_490))
                                                value_492 = _roots.keep(local_t2p_l2081_91e746e817_490)
                                                value_493 = value_492
                                            return value_493
                                        value_494 = _roots.keep(value_462())
                                        value_495 = _Cell(value_494)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_457, value_459, value_461, value_495)
                                        _stmt_stack[-1].append(value_496)
                                        value_497 = value_496
                                    local_t2p_l2082_b133ec412f_497 = value_497
                                    _roots.scopes[-1].append(local_t2p_l2082_b133ec412f_497)
                                _stmt_stack.append([])
                                try:
                                    value_499 = local_t2p_l2076_9111a9729a_433
                                    value_500 = _Cell(value_499)
                                    _stmt_stack[-1].append(value_500)
                                    value_501 = local_t2p_l2077_098d73c45b_436
                                    value_502 = _Cell(value_501)
                                    _stmt_stack[-1].append(value_502)
                                    value_503 = local_t2p_l2082_b133ec412f_497
                                    value_504 = _Cell(value_503)
                                    _stmt_stack[-1].append(value_504)
                                    value_505 = _Cell(True)
                                    _stmt_stack[-1].append(value_505)
                                    value_506 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_500, value_502, value_504, value_505)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_507 = local_t2p_l2082_b133ec412f_497
                                value_508 = value_507
                            value_509 = _roots.keep(value_508)
                    with _roots.heap.statement_context:
                        value_510 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_512 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                            _stmt_stack[-1].append(value_512)
                                            value_513 = _Cell(value_512)
                                            _stmt_stack[-1].append(value_513)
                                            value_514 = _Cell("context")
                                            _stmt_stack[-1].append(value_514)
                                            value_515 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_513, value_514)
                                            _stmt_stack[-1].append(value_515)
                                            local_t2p_l2083_eb28528119_515 = value_515
                                            _roots.scopes[-1].append(local_t2p_l2083_eb28528119_515)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_517 = local_t2p_l2083_eb28528119_515
                                            value_518 = _Cell(value_517)
                                            _stmt_stack[-1].append(value_518)
                                            value_519 = "emit"
                                            value_520 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_519,))
                                            _stmt_stack[-1].append(value_520)
                                            value_521 = _Cell(value_520)
                                            _stmt_stack[-1].append(value_521)
                                            value_522 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_518, value_521)
                                            _stmt_stack[-1].append(value_522)
                                            local_t2p_l2084_d8c24e59da_522 = value_522
                                            _roots.scopes[-1].append(local_t2p_l2084_d8c24e59da_522)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_524 = local_t2p_l2083_eb28528119_515
                                            value_525 = _Cell(value_524)
                                            _stmt_stack[-1].append(value_525)
                                            value_526 = local_t2p_l2084_d8c24e59da_522
                                            value_527 = _Cell(value_526)
                                            _stmt_stack[-1].append(value_527)
                                            value_528 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_525, value_527)
                                            _stmt_stack[-1].append(value_528)
                                            local_t2p_l2085_1636a98ccb_528 = value_528
                                            _roots.scopes[-1].append(local_t2p_l2085_1636a98ccb_528)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_530 = local_t2p_l2085_1636a98ccb_528
                                        value_531 = _Cell(value_530)
                                        _stmt_stack[-1].append(value_531)
                                        value_532 = local_t2p_l2083_eb28528119_515
                                        value_533 = _Cell(value_532)
                                        _stmt_stack[-1].append(value_533)
                                        value_534 = local_t2p_l2084_d8c24e59da_522
                                        value_535 = _Cell(value_534)
                                        _stmt_stack[-1].append(value_535)
                                        def value_536():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_537 = "internal/plugin"
                                                    value_538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_537,))
                                                    value_539 = _Cell(value_538)
                                                    value_540 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                                    value_541 = _Cell(value_540)
                                                    value_542 = _Vector([value_539, value_541], 2)
                                                    local_t2p_l2086_1afdb1e639_542 = _roots.bind(_Cell(value_542))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_544 = _roots.keep(local_t2p_l2086_1afdb1e639_542)
                                                value_545 = value_544
                                            return value_545
                                        value_546 = _roots.keep(value_536())
                                        value_547 = _Cell(value_546)
                                        _stmt_stack[-1].append(value_547)
                                        value_548 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_531, value_533, value_535, value_547)
                                        _stmt_stack[-1].append(value_548)
                                        value_549 = value_548
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_511:
                                if value_511.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2087_7ab6240dc0_549 = _roots.bind(_Cell(value_511.value))
                                        with _roots.heap.statement_context:
                                            def value_551():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_552 = _Cell("Promise")
                                                                        _stmt_stack[-1].append(value_552)
                                                                        value_553 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_553)
                                                                        value_554 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_552, value_553)
                                                                        _stmt_stack[-1].append(value_554)
                                                                        local_t2p_l2088_c9c74dd12a_554 = value_554
                                                                        _roots.scopes[-1].append(local_t2p_l2088_c9c74dd12a_554)
                                                                    with _roots.heap.statement_context:
                                                                        value_556 = local_t2p_l2088_c9c74dd12a_554
                                                                        value_557 = _Cell(value_556)
                                                                        _stmt_stack[-1].append(value_557)
                                                                        value_558 = "resolve"
                                                                        value_559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_558,))
                                                                        _stmt_stack[-1].append(value_559)
                                                                        value_560 = _Cell(value_559)
                                                                        _stmt_stack[-1].append(value_560)
                                                                        value_561 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_557, value_560)
                                                                        _stmt_stack[-1].append(value_561)
                                                                        local_t2p_l2089_45b0b1a2e8_561 = value_561
                                                                        _roots.scopes[-1].append(local_t2p_l2089_45b0b1a2e8_561)
                                                                    with _roots.heap.statement_context:
                                                                        value_563 = local_t2p_l2088_c9c74dd12a_554
                                                                        value_564 = _Cell(value_563)
                                                                        _stmt_stack[-1].append(value_564)
                                                                        value_565 = local_t2p_l2089_45b0b1a2e8_561
                                                                        value_566 = _Cell(value_565)
                                                                        _stmt_stack[-1].append(value_566)
                                                                        value_567 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_564, value_566)
                                                                        _stmt_stack[-1].append(value_567)
                                                                        local_t2p_l2090_40d09093cb_567 = value_567
                                                                        _roots.scopes[-1].append(local_t2p_l2090_40d09093cb_567)
                                                                    value_569 = local_t2p_l2090_40d09093cb_567
                                                                    value_570 = _Cell(value_569)
                                                                    _stmt_stack[-1].append(value_570)
                                                                    value_571 = local_t2p_l2088_c9c74dd12a_554
                                                                    value_572 = _Cell(value_571)
                                                                    _stmt_stack[-1].append(value_572)
                                                                    value_573 = local_t2p_l2089_45b0b1a2e8_561
                                                                    value_574 = _Cell(value_573)
                                                                    _stmt_stack[-1].append(value_574)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_575 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                                                                    local_t2p_l2091_43a546c83e_575 = value_575
                                                                                    _roots.scopes[-1].append(local_t2p_l2091_43a546c83e_575)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_577 = local_t2p_l2091_43a546c83e_575
                                                                                    value_578 = _Cell(value_577)
                                                                                    _stmt_stack[-1].append(value_578)
                                                                                    value_579 = "dispose"
                                                                                    value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_579,))
                                                                                    _stmt_stack[-1].append(value_580)
                                                                                    value_581 = _Cell(value_580)
                                                                                    _stmt_stack[-1].append(value_581)
                                                                                    value_582 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_578, value_581)
                                                                                    _stmt_stack[-1].append(value_582)
                                                                                    local_t2p_l2092_76ee652a21_582 = value_582
                                                                                    _roots.scopes[-1].append(local_t2p_l2092_76ee652a21_582)
                                                                                with _roots.heap.statement_context:
                                                                                    value_584 = local_t2p_l2091_43a546c83e_575
                                                                                    value_585 = _Cell(value_584)
                                                                                    _stmt_stack[-1].append(value_585)
                                                                                    value_586 = local_t2p_l2092_76ee652a21_582
                                                                                    value_587 = _Cell(value_586)
                                                                                    _stmt_stack[-1].append(value_587)
                                                                                    value_588 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_585, value_587)
                                                                                    _stmt_stack[-1].append(value_588)
                                                                                    local_t2p_l2093_ff2a4a20bf_588 = value_588
                                                                                    _roots.scopes[-1].append(local_t2p_l2093_ff2a4a20bf_588)
                                                                                value_590 = local_t2p_l2093_ff2a4a20bf_588
                                                                                value_591 = _Cell(value_590)
                                                                                _stmt_stack[-1].append(value_591)
                                                                                value_592 = local_t2p_l2091_43a546c83e_575
                                                                                value_593 = _Cell(value_592)
                                                                                _stmt_stack[-1].append(value_593)
                                                                                value_594 = local_t2p_l2092_76ee652a21_582
                                                                                value_595 = _Cell(value_594)
                                                                                _stmt_stack[-1].append(value_595)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_596 = _Vector([], 0)
                                                                                        local_t2p_l2094_42c33c169c_596 = _roots.bind(_Cell(value_596))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_598 = _roots.keep(local_t2p_l2094_42c33c169c_596)
                                                                                    value_599 = value_598
                                                                                value_600 = _Cell(value_599)
                                                                                _stmt_stack[-1].append(value_600)
                                                                                value_601 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_591, value_593, value_595, value_600)
                                                                                _stmt_stack[-1].append(value_601)
                                                                                value_602 = value_601
                                                                            value_603 = _Cell(value_602)
                                                                            _stmt_stack[-1].append(value_603)
                                                                            value_604 = _roots.keep(_Vector([value_603], 1))
                                                                            local_t2p_l2095_3d3e3e9249_604 = _roots.bind(_Cell(value_604))
                                                                        value_606 = _roots.keep(local_t2p_l2095_3d3e3e9249_604)
                                                                        value_607 = value_606
                                                                    value_608 = _Cell(value_607)
                                                                    _stmt_stack[-1].append(value_608)
                                                                    value_609 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_570, value_572, value_574, value_608)
                                                                    _stmt_stack[-1].append(value_609)
                                                                    value_610 = value_609
                                                                local_t2p_l2096_4af9f99203_610 = value_610
                                                                _roots.scopes[-1].append(local_t2p_l2096_4af9f99203_610)
                                                            with _roots.heap.statement_context:
                                                                value_612 = local_t2p_l2096_4af9f99203_610
                                                                value_613 = _Cell(value_612)
                                                                _stmt_stack[-1].append(value_613)
                                                                value_614 = "catch"
                                                                value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_614,))
                                                                _stmt_stack[-1].append(value_615)
                                                                value_616 = _Cell(value_615)
                                                                _stmt_stack[-1].append(value_616)
                                                                value_617 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_613, value_616)
                                                                _stmt_stack[-1].append(value_617)
                                                                local_t2p_l2097_bcef4ff140_617 = value_617
                                                                _roots.scopes[-1].append(local_t2p_l2097_bcef4ff140_617)
                                                            with _roots.heap.statement_context:
                                                                value_619 = local_t2p_l2096_4af9f99203_610
                                                                value_620 = _Cell(value_619)
                                                                _stmt_stack[-1].append(value_620)
                                                                value_621 = local_t2p_l2097_bcef4ff140_617
                                                                value_622 = _Cell(value_621)
                                                                _stmt_stack[-1].append(value_622)
                                                                value_623 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_620, value_622)
                                                                _stmt_stack[-1].append(value_623)
                                                                local_t2p_l2098_c450038df6_623 = value_623
                                                                _roots.scopes[-1].append(local_t2p_l2098_c450038df6_623)
                                                            value_625 = local_t2p_l2098_c450038df6_623
                                                            value_626 = _Cell(value_625)
                                                            _stmt_stack[-1].append(value_626)
                                                            value_627 = local_t2p_l2096_4af9f99203_610
                                                            value_628 = _Cell(value_627)
                                                            _stmt_stack[-1].append(value_628)
                                                            value_629 = local_t2p_l2097_bcef4ff140_617
                                                            value_630 = _Cell(value_629)
                                                            _stmt_stack[-1].append(value_630)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_631 = _Cell("")
                                                                    _stmt_stack[-1].append(value_631)
                                                                    value_632 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_632)
                                                                    value_633 = _Cell("")
                                                                    _stmt_stack[-1].append(value_633)
                                                                    value_634 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_634)
                                                                    value_635 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_635)
                                                                    value_636 = local_t2p_l2036_27cc9f395a_0.get()
                                                                    _stmt_stack[-1].append(value_636)
                                                                    value_637 = _Cell(value_636)
                                                                    _stmt_stack[-1].append(value_637)
                                                                    value_638 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                                                    _stmt_stack[-1].append(value_638)
                                                                    value_639 = _Cell(value_638)
                                                                    _stmt_stack[-1].append(value_639)
                                                                    def value_640(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_641 = capture0.get()
                                                                            value_642 = _Cell(value_641)
                                                                            value_643 = capture1.get()
                                                                            value_644 = _storage._copy_1aae260824799b(value_643, True)
                                                                            value_645 = _Cell(value_644)
                                                                            return value_640(value_642, value_645)
                                                                        return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b), (state, capture0, capture1,))
                                                                    value_646 = _roots.keep(value_640(value_637, value_639))
                                                                    value_647 = _Cell(value_646)
                                                                    _stmt_stack[-1].append(value_647)
                                                                    value_648 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_631, value_632, value_633, value_634, value_635, value_647)
                                                                    _stmt_stack[-1].append(value_648)
                                                                    value_649 = _Cell(value_648)
                                                                    _stmt_stack[-1].append(value_649)
                                                                    value_650 = _roots.keep(_Vector([value_649], 1))
                                                                    local_t2p_l2099_6c4d28240f_650 = _roots.bind(_Cell(value_650))
                                                                value_652 = _roots.keep(local_t2p_l2099_6c4d28240f_650)
                                                                value_653 = value_652
                                                            value_654 = _Cell(value_653)
                                                            _stmt_stack[-1].append(value_654)
                                                            value_655 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_626, value_628, value_630, value_654)
                                                            _stmt_stack[-1].append(value_655)
                                                            value_656 = value_655
                                                    value_657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_657)
                                                    value_658 = value_657
                                                return value_658
                                            value_659 = _roots.keep(value_551())
                                        _stmt_stack.append([])
                                        try:
                                            value_660 = local_t2p_l2087_7ab6240dc0_549.get()
                                            _stmt_stack[-1].append(value_660)
                                            raise _Thrown("_exception_1aae260824799b", value_660, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_511:
                            value_510 = value_511
                        if not isinstance(value_510, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_510):
                                    pass
                            except BaseException as value_511:
                                value_510 = value_511
                        if value_510 is not None:
                            raise value_510
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_661 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                _stmt_stack[-1].append(value_661)
                                value_662 = _Cell(value_661)
                                _stmt_stack[-1].append(value_662)
                                value_663 = _Cell("uid")
                                _stmt_stack[-1].append(value_663)
                                value_664 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_662, value_663)
                                _stmt_stack[-1].append(value_664)
                                value_665 = _Cell(value_664)
                                _stmt_stack[-1].append(value_665)
                                value_666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                _stmt_stack[-1].append(value_666)
                                value_667 = _Cell(value_666)
                                _stmt_stack[-1].append(value_667)
                                value_668 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_665, value_667)
                                value_669 = not (value_668)
                                value_670 = value_669
                                value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_670,))
                                _stmt_stack[-1].append(value_671)
                                local_t2p_l2100_975617c521_671 = value_671
                                _roots.scopes[-1].append(local_t2p_l2100_975617c521_671)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_673 = local_t2p_l2100_975617c521_671
                            value_674 = _Cell(value_673)
                            _stmt_stack[-1].append(value_674)
                            value_675 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_674)
                            if value_675:
                                value_677 = local_t2p_l2038_28969877e9_2.get()
                                _stmt_stack[-1].append(value_677)
                                value_678 = _Cell(value_677)
                                _stmt_stack[-1].append(value_678)
                                value_679 = _Cell("fiber")
                                _stmt_stack[-1].append(value_679)
                                value_680 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_678, value_679)
                                _stmt_stack[-1].append(value_680)
                                value_681 = _Cell(value_680)
                                _stmt_stack[-1].append(value_681)
                                value_682 = _Cell("state")
                                _stmt_stack[-1].append(value_682)
                                value_683 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_681, value_682)
                                _stmt_stack[-1].append(value_683)
                                value_684 = _Cell(value_683)
                                _stmt_stack[-1].append(value_684)
                                value_685 = 5.0
                                value_686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_685,))
                                _stmt_stack[-1].append(value_686)
                                value_687 = _Cell(value_686)
                                _stmt_stack[-1].append(value_687)
                                value_688 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStrictEqual_115783____2fb4a1742e(state, value_684, value_687)
                                value_689 = not (value_688)
                                value_690 = value_689
                                value_691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_690,))
                                _stmt_stack[-1].append(value_691)
                                value_676 = value_691
                            else:
                                value_692 = local_t2p_l2100_975617c521_671
                                value_676 = value_692
                            value_693 = _roots.keep(value_676)
                        value_694 = _Cell(value_693)
                        _stmt_stack[-1].append(value_694)
                        value_695 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_132505____4388c84336(state, value_694)
                        if value_695:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_696():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_697 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_697)
                                                    value_698 = _Cell(True)
                                                    _stmt_stack[-1].append(value_698)
                                                    value_699 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_697, value_698)
                                                    _stmt_stack[-1].append(value_699)
                                                    local_t2p_l2101_1e0f983156_699 = value_699
                                                    _roots.scopes[-1].append(local_t2p_l2101_1e0f983156_699)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_701 = local_t2p_l2101_1e0f983156_699
                                                    value_702 = _Cell(value_701)
                                                    _stmt_stack[-1].append(value_702)
                                                    value_703 = "keys"
                                                    value_704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_703,))
                                                    _stmt_stack[-1].append(value_704)
                                                    value_705 = _Cell(value_704)
                                                    _stmt_stack[-1].append(value_705)
                                                    value_706 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_702, value_705)
                                                    _stmt_stack[-1].append(value_706)
                                                    local_t2p_l2102_2598e014ed_706 = value_706
                                                    _roots.scopes[-1].append(local_t2p_l2102_2598e014ed_706)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_708 = local_t2p_l2101_1e0f983156_699
                                                    value_709 = _Cell(value_708)
                                                    _stmt_stack[-1].append(value_709)
                                                    value_710 = local_t2p_l2102_2598e014ed_706
                                                    value_711 = _Cell(value_710)
                                                    _stmt_stack[-1].append(value_711)
                                                    value_712 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_709, value_711)
                                                    _stmt_stack[-1].append(value_712)
                                                    local_t2p_l2103_5cfb7cc800_712 = value_712
                                                    _roots.scopes[-1].append(local_t2p_l2103_5cfb7cc800_712)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_714 = local_t2p_l2103_5cfb7cc800_712
                                                value_715 = _Cell(value_714)
                                                _stmt_stack[-1].append(value_715)
                                                value_716 = local_t2p_l2101_1e0f983156_699
                                                value_717 = _Cell(value_716)
                                                _stmt_stack[-1].append(value_717)
                                                value_718 = local_t2p_l2102_2598e014ed_706
                                                value_719 = _Cell(value_718)
                                                _stmt_stack[-1].append(value_719)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_720 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = _Cell(value_720)
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = _Cell("inject")
                                                        _stmt_stack[-1].append(value_722)
                                                        value_723 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_721, value_722)
                                                        _stmt_stack[-1].append(value_723)
                                                        value_724 = _Cell(value_723)
                                                        _stmt_stack[-1].append(value_724)
                                                        value_725 = _roots.keep(_Vector([value_724], 1))
                                                        local_t2p_l2104_b1b175acc2_725 = _roots.bind(_Cell(value_725))
                                                    value_727 = _roots.keep(local_t2p_l2104_b1b175acc2_725)
                                                    value_728 = value_727
                                                value_729 = _Cell(value_728)
                                                _stmt_stack[-1].append(value_729)
                                                value_730 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_715, value_717, value_719, value_729)
                                                _stmt_stack[-1].append(value_730)
                                                value_731 = value_730
                                            return value_731
                                        value_732 = _roots.keep(value_696())
                                        value_733 = _Cell(value_732)
                                        _stmt_stack[-1].append(value_733)
                                        value_734 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStart_276210____025d72891f(state, value_733)
                                        _stmt_stack[-1].append(value_734)
                                        local_t2p_l2105_801448df85_734 = _roots.bind(_Cell(value_734))
                                    _stmt_stack.append([])
                                    try:
                                        value_736 = local_t2p_l2105_801448df85_734.get()
                                        _stmt_stack[-1].append(value_736)
                                        value_737 = _Cell(value_736)
                                        _stmt_stack[-1].append(value_737)
                                        value_738 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_738)
                                        value_739 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_737, value_738)
                                        local_t2p_l2106_051697abad_739 = value_739
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_741 = None
                                        try:
                                            try:
                                                def value_743():
                                                    nonlocal local_t2p_l2106_051697abad_739
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_744 = local_t2p_l2106_051697abad_739
                                                                value_745 = value_744 >= 0.0
                                                                value_746 = value_745
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_746:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_747 = local_t2p_l2105_801448df85_734.get()
                                                                    _stmt_stack[-1].append(value_747)
                                                                    value_748 = _Cell(value_747)
                                                                    _stmt_stack[-1].append(value_748)
                                                                    value_749 = local_t2p_l2106_051697abad_739
                                                                    value_750 = _Cell(value_749)
                                                                    _stmt_stack[-1].append(value_750)
                                                                    value_751 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_281051____a2df1ec767(state, value_748, value_750)
                                                                    _stmt_stack[-1].append(value_751)
                                                                    value_752 = _Cell(value_751)
                                                                    _stmt_stack[-1].append(value_752)
                                                                    value_753 = unit_73e301235121.fn_t2p_rt_core_ts_jsToStringChecked_132111__743ac80b4c(state, value_752)
                                                                    local_t2p_l2107_a0cbf44aea_753 = value_753
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_755 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                                                            local_t2p_l2108_9e66f3446d_755 = value_755
                                                                            _roots.scopes[-1].append(local_t2p_l2108_9e66f3446d_755)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_757 = local_t2p_l2108_9e66f3446d_755
                                                                            value_758 = _Cell(value_757)
                                                                            _stmt_stack[-1].append(value_758)
                                                                            value_759 = "_checkImpl"
                                                                            value_760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_759,))
                                                                            _stmt_stack[-1].append(value_760)
                                                                            value_761 = _Cell(value_760)
                                                                            _stmt_stack[-1].append(value_761)
                                                                            value_762 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_758, value_761)
                                                                            _stmt_stack[-1].append(value_762)
                                                                            local_t2p_l2109_5d405c40ec_762 = value_762
                                                                            _roots.scopes[-1].append(local_t2p_l2109_5d405c40ec_762)
                                                                        with _roots.heap.statement_context:
                                                                            value_764 = local_t2p_l2108_9e66f3446d_755
                                                                            value_765 = _Cell(value_764)
                                                                            _stmt_stack[-1].append(value_765)
                                                                            value_766 = local_t2p_l2109_5d405c40ec_762
                                                                            value_767 = _Cell(value_766)
                                                                            _stmt_stack[-1].append(value_767)
                                                                            value_768 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_765, value_767)
                                                                            _stmt_stack[-1].append(value_768)
                                                                            local_t2p_l2110_cc7109ba0f_768 = value_768
                                                                            _roots.scopes[-1].append(local_t2p_l2110_cc7109ba0f_768)
                                                                        value_770 = local_t2p_l2110_cc7109ba0f_768
                                                                        value_771 = _Cell(value_770)
                                                                        _stmt_stack[-1].append(value_771)
                                                                        value_772 = local_t2p_l2108_9e66f3446d_755
                                                                        value_773 = _Cell(value_772)
                                                                        _stmt_stack[-1].append(value_773)
                                                                        value_774 = local_t2p_l2109_5d405c40ec_762
                                                                        value_775 = _Cell(value_774)
                                                                        _stmt_stack[-1].append(value_775)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_776 = local_t2p_l2107_a0cbf44aea_753
                                                                                value_777 = value_776
                                                                                value_778 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_777,))
                                                                                value_779 = _Cell(value_778)
                                                                                value_780 = _Vector([value_779], 1)
                                                                                local_t2p_l2111_6ade49251f_780 = _roots.bind(_Cell(value_780))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_782 = _roots.keep(local_t2p_l2111_6ade49251f_780)
                                                                            value_783 = value_782
                                                                        value_784 = _Cell(value_783)
                                                                        _stmt_stack[-1].append(value_784)
                                                                        value_785 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_771, value_773, value_775, value_784)
                                                                        _stmt_stack[-1].append(value_785)
                                                                        value_786 = value_785
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_787 = local_t2p_l2105_801448df85_734.get()
                                                                    _stmt_stack[-1].append(value_787)
                                                                    value_788 = _Cell(value_787)
                                                                    _stmt_stack[-1].append(value_788)
                                                                    value_789 = local_t2p_l2106_051697abad_739
                                                                    value_790 = value_789 + 1.0
                                                                    value_791 = _Cell(value_790)
                                                                    _stmt_stack[-1].append(value_791)
                                                                    value_792 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfNext_279524____edc7f3f30b(state, value_788, value_791)
                                                                    local_t2p_l2106_051697abad_739 = value_792
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_743()
                                            except _Thrown as value_742:
                                                if value_742.type_key == "_exception_1aae260824799b":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l2112_efb6af0976_792 = _roots.bind(_Cell(value_742.value))
                                                        with _roots.heap.statement_context:
                                                            value_794 = None
                                                            try:
                                                                try:
                                                                    def value_796():
                                                                        nonlocal local_t2p_l2106_051697abad_739
                                                                        with _roots.heap.statement_context:
                                                                            value_797 = local_t2p_l2105_801448df85_734.get()
                                                                            _stmt_stack[-1].append(value_797)
                                                                            value_798 = _Cell(value_797)
                                                                            _stmt_stack[-1].append(value_798)
                                                                            value_799 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_798)
                                                                    value_796()
                                                                except _Thrown as value_795:
                                                                    if value_795.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2113_72e716c4eb_799 = _roots.bind(_Cell(value_795.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_795:
                                                                value_794 = value_795
                                                            if not isinstance(value_794, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_794):
                                                                        pass
                                                                except BaseException as value_795:
                                                                    value_794 = value_795
                                                            if value_794 is not None:
                                                                raise value_794
                                                        with _roots.heap.statement_context:
                                                            value_801 = local_t2p_l2112_efb6af0976_792.get()
                                                            _stmt_stack[-1].append(value_801)
                                                            raise _Thrown("_exception_1aae260824799b", value_801, True)
                                                else:
                                                    raise
                                        except BaseException as value_742:
                                            value_741 = value_742
                                        if not isinstance(value_741, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_741):
                                                    def value_802():
                                                        nonlocal local_t2p_l2106_051697abad_739
                                                        with _roots.heap.statement_context:
                                                            value_803 = local_t2p_l2105_801448df85_734.get()
                                                            _stmt_stack[-1].append(value_803)
                                                            value_804 = _Cell(value_803)
                                                            _stmt_stack[-1].append(value_804)
                                                            value_805 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForOfClose_278672____a783bc81d4(state, value_804)
                                                    value_802()
                                            except BaseException as value_742:
                                                value_741 = value_742
                                        if value_741 is not None:
                                            raise value_741
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_806 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                        local_t2p_l2114_3c49b0c4ba_806 = value_806
                                        _roots.scopes[-1].append(local_t2p_l2114_3c49b0c4ba_806)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_808 = local_t2p_l2114_3c49b0c4ba_806
                                        value_809 = _Cell(value_808)
                                        _stmt_stack[-1].append(value_809)
                                        value_810 = "_refresh"
                                        value_811 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_810,))
                                        _stmt_stack[-1].append(value_811)
                                        value_812 = _Cell(value_811)
                                        _stmt_stack[-1].append(value_812)
                                        value_813 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_809, value_812)
                                        _stmt_stack[-1].append(value_813)
                                        local_t2p_l2115_20f3613a15_813 = value_813
                                        _roots.scopes[-1].append(local_t2p_l2115_20f3613a15_813)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_815 = local_t2p_l2114_3c49b0c4ba_806
                                        value_816 = _Cell(value_815)
                                        _stmt_stack[-1].append(value_816)
                                        value_817 = local_t2p_l2115_20f3613a15_813
                                        value_818 = _Cell(value_817)
                                        _stmt_stack[-1].append(value_818)
                                        value_819 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_816, value_818)
                                        _stmt_stack[-1].append(value_819)
                                        local_t2p_l2116_a66c5806b9_819 = value_819
                                        _roots.scopes[-1].append(local_t2p_l2116_a66c5806b9_819)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_821 = local_t2p_l2116_a66c5806b9_819
                                    value_822 = _Cell(value_821)
                                    _stmt_stack[-1].append(value_822)
                                    value_823 = local_t2p_l2114_3c49b0c4ba_806
                                    value_824 = _Cell(value_823)
                                    _stmt_stack[-1].append(value_824)
                                    value_825 = local_t2p_l2115_20f3613a15_813
                                    value_826 = _Cell(value_825)
                                    _stmt_stack[-1].append(value_826)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_827 = _Vector([], 0)
                                            local_t2p_l2117_42f2b061dc_827 = _roots.bind(_Cell(value_827))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_829 = _roots.keep(local_t2p_l2117_42f2b061dc_827)
                                        value_830 = value_829
                                    value_831 = _Cell(value_830)
                                    _stmt_stack[-1].append(value_831)
                                    value_832 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_822, value_824, value_826, value_831)
                                    _stmt_stack[-1].append(value_832)
                                    value_833 = value_832
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_834 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2118_3a811a72ad_834 = value_834
                                _roots.scopes[-1].append(local_t2p_l2118_3a811a72ad_834)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_836 = "uid"
                                value_837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_836,))
                                local_t2p_l2119_d25c22f72e_837 = value_837
                                _roots.scopes[-1].append(local_t2p_l2119_d25c22f72e_837)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_839 = 0.0
                                    value_840 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_839,))
                                    local_t2p_l2120_0c71126b93_840 = value_840
                                    _roots.scopes[-1].append(local_t2p_l2120_0c71126b93_840)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_842 = local_t2p_l2118_3a811a72ad_834
                                    value_843 = _Cell(value_842)
                                    _stmt_stack[-1].append(value_843)
                                    value_844 = local_t2p_l2119_d25c22f72e_837
                                    value_845 = _Cell(value_844)
                                    _stmt_stack[-1].append(value_845)
                                    value_846 = local_t2p_l2120_0c71126b93_840
                                    value_847 = _Cell(value_846)
                                    _stmt_stack[-1].append(value_847)
                                    value_848 = _Cell(True)
                                    _stmt_stack[-1].append(value_848)
                                    value_849 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_843, value_845, value_847, value_848)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_850 = local_t2p_l2120_0c71126b93_840
                                value_851 = value_850
                            value_852 = _roots.keep(value_851)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_853 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2121_c76f1d3870_853 = value_853
                                _roots.scopes[-1].append(local_t2p_l2121_c76f1d3870_853)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_855 = "ctx"
                                value_856 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_855,))
                                local_t2p_l2122_6c96736bc2_856 = value_856
                                _roots.scopes[-1].append(local_t2p_l2122_6c96736bc2_856)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_858 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                            local_t2p_l2123_8a9aa65f75_858 = _roots.bind(_Cell(value_858))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_860 = "context"
                                            value_861 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_860,))
                                            local_t2p_l2124_0126ad29f4_861 = _roots.bind(_Cell(value_861))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_863():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_864 = local_t2p_l2038_28969877e9_2.get()
                                                    local_t2p_l2125_8e365ce96a_864 = value_864
                                                    _roots.scopes[-1].append(local_t2p_l2125_8e365ce96a_864)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_866 = local_t2p_l2123_8a9aa65f75_858.get()
                                                    _stmt_stack[-1].append(value_866)
                                                    value_867 = _Cell(value_866)
                                                    _stmt_stack[-1].append(value_867)
                                                    value_868 = local_t2p_l2124_0126ad29f4_861.get()
                                                    _stmt_stack[-1].append(value_868)
                                                    value_869 = _Cell(value_868)
                                                    _stmt_stack[-1].append(value_869)
                                                    value_870 = local_t2p_l2125_8e365ce96a_864
                                                    value_871 = _Cell(value_870)
                                                    _stmt_stack[-1].append(value_871)
                                                    value_872 = _Cell(True)
                                                    _stmt_stack[-1].append(value_872)
                                                    value_873 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_867, value_869, value_871, value_872)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_874 = local_t2p_l2125_8e365ce96a_864
                                                value_875 = value_874
                                            return value_875
                                        value_876 = _roots.keep(value_863())
                                        value_877 = value_876
                                    local_t2p_l2126_883c1cfee5_877 = value_877
                                    _roots.scopes[-1].append(local_t2p_l2126_883c1cfee5_877)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_879 = local_t2p_l2121_c76f1d3870_853
                                    value_880 = _Cell(value_879)
                                    _stmt_stack[-1].append(value_880)
                                    value_881 = local_t2p_l2122_6c96736bc2_856
                                    value_882 = _Cell(value_881)
                                    _stmt_stack[-1].append(value_882)
                                    value_883 = local_t2p_l2126_883c1cfee5_877
                                    value_884 = _Cell(value_883)
                                    _stmt_stack[-1].append(value_884)
                                    value_885 = _Cell(True)
                                    _stmt_stack[-1].append(value_885)
                                    value_886 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_880, value_882, value_884, value_885)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_887 = local_t2p_l2126_883c1cfee5_877
                                value_888 = value_887
                            value_889 = _roots.keep(value_888)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_890 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2127_9e69c2e225_890 = value_890
                                _roots.scopes[-1].append(local_t2p_l2127_9e69c2e225_890)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_892 = "state"
                                value_893 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_892,))
                                local_t2p_l2128_b9cd7f34da_893 = value_893
                                _roots.scopes[-1].append(local_t2p_l2128_b9cd7f34da_893)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_895 = 2.0
                                    value_896 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_895,))
                                    local_t2p_l2129_037c0c526d_896 = value_896
                                    _roots.scopes[-1].append(local_t2p_l2129_037c0c526d_896)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_898 = local_t2p_l2127_9e69c2e225_890
                                    value_899 = _Cell(value_898)
                                    _stmt_stack[-1].append(value_899)
                                    value_900 = local_t2p_l2128_b9cd7f34da_893
                                    value_901 = _Cell(value_900)
                                    _stmt_stack[-1].append(value_901)
                                    value_902 = local_t2p_l2129_037c0c526d_896
                                    value_903 = _Cell(value_902)
                                    _stmt_stack[-1].append(value_903)
                                    value_904 = _Cell(True)
                                    _stmt_stack[-1].append(value_904)
                                    value_905 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_899, value_901, value_903, value_904)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_906 = local_t2p_l2129_037c0c526d_896
                                value_907 = value_906
                            value_908 = _roots.keep(value_907)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_909 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2130_58ab0aff0d_909 = value_909
                                _roots.scopes[-1].append(local_t2p_l2130_58ab0aff0d_909)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_911 = "committed"
                                value_912 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_911,))
                                local_t2p_l2131_81d0144348_912 = value_912
                                _roots.scopes[-1].append(local_t2p_l2131_81d0144348_912)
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
                                            value_914 = _Cell("Object")
                                            _stmt_stack[-1].append(value_914)
                                            value_915 = _Cell(True)
                                            _stmt_stack[-1].append(value_915)
                                            value_916 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_914, value_915)
                                            _stmt_stack[-1].append(value_916)
                                            local_t2p_l2132_a3de062bdb_916 = value_916
                                            _roots.scopes[-1].append(local_t2p_l2132_a3de062bdb_916)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_918 = local_t2p_l2132_a3de062bdb_916
                                            value_919 = _Cell(value_918)
                                            _stmt_stack[-1].append(value_919)
                                            value_920 = "create"
                                            value_921 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_920,))
                                            _stmt_stack[-1].append(value_921)
                                            value_922 = _Cell(value_921)
                                            _stmt_stack[-1].append(value_922)
                                            value_923 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_1248_21bd0ffc7e(state, value_919, value_922)
                                            _stmt_stack[-1].append(value_923)
                                            local_t2p_l2133_a1f614e70a_923 = value_923
                                            _roots.scopes[-1].append(local_t2p_l2133_a1f614e70a_923)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_925 = local_t2p_l2132_a3de062bdb_916
                                            value_926 = _Cell(value_925)
                                            _stmt_stack[-1].append(value_926)
                                            value_927 = local_t2p_l2133_a1f614e70a_923
                                            value_928 = _Cell(value_927)
                                            _stmt_stack[-1].append(value_928)
                                            value_929 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_926, value_928)
                                            _stmt_stack[-1].append(value_929)
                                            local_t2p_l2134_d72e05915b_929 = value_929
                                            _roots.scopes[-1].append(local_t2p_l2134_d72e05915b_929)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_931 = local_t2p_l2134_d72e05915b_929
                                        value_932 = _Cell(value_931)
                                        _stmt_stack[-1].append(value_932)
                                        value_933 = local_t2p_l2132_a3de062bdb_916
                                        value_934 = _Cell(value_933)
                                        _stmt_stack[-1].append(value_934)
                                        value_935 = local_t2p_l2133_a1f614e70a_923
                                        value_936 = _Cell(value_935)
                                        _stmt_stack[-1].append(value_936)
                                        def value_937():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_938 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                                    value_939 = _Cell(value_938)
                                                    value_940 = _Vector([value_939], 1)
                                                    local_t2p_l2135_a8c0a85d66_940 = _roots.bind(_Cell(value_940))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_942 = _roots.keep(local_t2p_l2135_a8c0a85d66_940)
                                                value_943 = value_942
                                            return value_943
                                        value_944 = _roots.keep(value_937())
                                        value_945 = _Cell(value_944)
                                        _stmt_stack[-1].append(value_945)
                                        value_946 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallPropertyMember_1288_4bc2357a5f(state, value_932, value_934, value_936, value_945)
                                        _stmt_stack[-1].append(value_946)
                                        value_947 = value_946
                                    local_t2p_l2136_a5b7911545_947 = value_947
                                    _roots.scopes[-1].append(local_t2p_l2136_a5b7911545_947)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_949 = local_t2p_l2130_58ab0aff0d_909
                                    value_950 = _Cell(value_949)
                                    _stmt_stack[-1].append(value_950)
                                    value_951 = local_t2p_l2131_81d0144348_912
                                    value_952 = _Cell(value_951)
                                    _stmt_stack[-1].append(value_952)
                                    value_953 = local_t2p_l2136_a5b7911545_947
                                    value_954 = _Cell(value_953)
                                    _stmt_stack[-1].append(value_954)
                                    value_955 = _Cell(True)
                                    _stmt_stack[-1].append(value_955)
                                    value_956 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_950, value_952, value_954, value_955)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_957 = local_t2p_l2136_a5b7911545_947
                                value_958 = value_957
                            value_959 = _roots.keep(value_958)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_960 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2137_bb41b57ae8_960 = value_960
                                _roots.scopes[-1].append(local_t2p_l2137_bb41b57ae8_960)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_962 = "_runner"
                                value_963 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_962,))
                                local_t2p_l2138_70ba8f31e4_963 = value_963
                                _roots.scopes[-1].append(local_t2p_l2138_70ba8f31e4_963)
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
                                            value_965 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_965)
                                            local_t2p_l2139_af7692fc3a_965 = value_965
                                            _roots.scopes[-1].append(local_t2p_l2139_af7692fc3a_965)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_967 = local_t2p_l2139_af7692fc3a_965
                                            value_968 = _Cell(value_967)
                                            _stmt_stack[-1].append(value_968)
                                            value_969 = _Cell("epoch")
                                            _stmt_stack[-1].append(value_969)
                                            value_970 = "0"
                                            value_971 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_970,))
                                            _stmt_stack[-1].append(value_971)
                                            value_972 = _Cell(value_971)
                                            _stmt_stack[-1].append(value_972)
                                            value_973 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_968, value_969, value_972)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_974 = local_t2p_l2139_af7692fc3a_965
                                            value_975 = _Cell(value_974)
                                            _stmt_stack[-1].append(value_975)
                                            value_976 = _Cell("getOuterStack")
                                            _stmt_stack[-1].append(value_976)
                                            value_977 = local_t2p_l2042_9a17d679af_6.get()
                                            _stmt_stack[-1].append(value_977)
                                            value_978 = _Cell(value_977)
                                            _stmt_stack[-1].append(value_978)
                                            value_979 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_975, value_976, value_978)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_980 = local_t2p_l2139_af7692fc3a_965
                                            value_981 = _Cell(value_980)
                                            _stmt_stack[-1].append(value_981)
                                            value_982 = _Cell("execute")
                                            _stmt_stack[-1].append(value_982)
                                            value_983 = _Cell("execute")
                                            _stmt_stack[-1].append(value_983)
                                            value_984 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_984)
                                            value_985 = _Cell("")
                                            _stmt_stack[-1].append(value_985)
                                            value_986 = _Cell(False)
                                            _stmt_stack[-1].append(value_986)
                                            value_987 = _Cell(True)
                                            _stmt_stack[-1].append(value_987)
                                            value_988 = local_t2p_l2036_27cc9f395a_0.get()
                                            _stmt_stack[-1].append(value_988)
                                            value_989 = _Cell(value_988)
                                            _stmt_stack[-1].append(value_989)
                                            def value_990(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_991 = capture0.get()
                                                    value_992 = _Cell(value_991)
                                                    return value_990(value_992)
                                                return _Function(fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_call_1242_97cc180456), (state, capture0,))
                                            value_993 = _roots.keep(value_990(value_989))
                                            value_994 = _Cell(value_993)
                                            _stmt_stack[-1].append(value_994)
                                            value_995 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_983, value_984, value_985, value_986, value_987, value_994)
                                            _stmt_stack[-1].append(value_995)
                                            value_996 = _Cell(value_995)
                                            _stmt_stack[-1].append(value_996)
                                            value_997 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_981, value_982, value_996)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_998 = local_t2p_l2139_af7692fc3a_965
                                            value_999 = _Cell(value_998)
                                            _stmt_stack[-1].append(value_999)
                                            value_1000 = _Cell("collect")
                                            _stmt_stack[-1].append(value_1000)
                                            value_1001 = local_t2p_l2054_6957ba8b43_222
                                            value_1002 = _Cell(value_1001)
                                            _stmt_stack[-1].append(value_1002)
                                            value_1003 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1002)
                                            _stmt_stack[-1].append(value_1003)
                                            value_1004 = _Cell(value_1003)
                                            _stmt_stack[-1].append(value_1004)
                                            value_1005 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_999, value_1000, value_1004)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1006 = local_t2p_l2139_af7692fc3a_965
                                        value_1007 = value_1006
                                    local_t2p_l2140_a332380b36_1007 = value_1007
                                    _roots.scopes[-1].append(local_t2p_l2140_a332380b36_1007)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1009 = local_t2p_l2137_bb41b57ae8_960
                                    value_1010 = _Cell(value_1009)
                                    _stmt_stack[-1].append(value_1010)
                                    value_1011 = local_t2p_l2138_70ba8f31e4_963
                                    value_1012 = _Cell(value_1011)
                                    _stmt_stack[-1].append(value_1012)
                                    value_1013 = local_t2p_l2140_a332380b36_1007
                                    value_1014 = _Cell(value_1013)
                                    _stmt_stack[-1].append(value_1014)
                                    value_1015 = _Cell(True)
                                    _stmt_stack[-1].append(value_1015)
                                    value_1016 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_1010, value_1012, value_1014, value_1015)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1017 = local_t2p_l2140_a332380b36_1007
                                value_1018 = value_1017
                            value_1019 = _roots.keep(value_1018)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_1020 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                local_t2p_l2141_f343ed8047_1020 = value_1020
                                _roots.scopes[-1].append(local_t2p_l2141_f343ed8047_1020)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_1022 = "dispose"
                                value_1023 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_1022,))
                                local_t2p_l2142_9ddc4df635_1023 = value_1023
                                _roots.scopes[-1].append(local_t2p_l2142_9ddc4df635_1023)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1025 = _Cell("")
                                    _stmt_stack[-1].append(value_1025)
                                    value_1026 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1026)
                                    value_1027 = _Cell("")
                                    _stmt_stack[-1].append(value_1027)
                                    value_1028 = _Cell(False)
                                    _stmt_stack[-1].append(value_1028)
                                    value_1029 = _Cell(True)
                                    _stmt_stack[-1].append(value_1029)
                                    value_1030 = local_t2p_l2036_27cc9f395a_0.get()
                                    _stmt_stack[-1].append(value_1030)
                                    value_1031 = _Cell(value_1030)
                                    _stmt_stack[-1].append(value_1031)
                                    value_1032 = local_t2p_l2037_9cbfb3c1ef_1.get()
                                    _stmt_stack[-1].append(value_1032)
                                    value_1033 = _Cell(value_1032)
                                    _stmt_stack[-1].append(value_1033)
                                    def value_1034(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1248_1359345f7a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1035 = capture0.get()
                                            value_1036 = _Cell(value_1035)
                                            value_1037 = capture1.get()
                                            value_1038 = _storage._copy_1aae260824799b(value_1037, True)
                                            value_1039 = _Cell(value_1038)
                                            return value_1034(value_1036, value_1039)
                                        return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1248_1359345f7a, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1248_1359345f7a), (state, capture0, capture1,))
                                    value_1040 = _roots.keep(value_1034(value_1031, value_1033))
                                    value_1041 = _Cell(value_1040)
                                    _stmt_stack[-1].append(value_1041)
                                    value_1042 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_1025, value_1026, value_1027, value_1028, value_1029, value_1041)
                                    _stmt_stack[-1].append(value_1042)
                                    local_t2p_l2143_af3c324277_1042 = value_1042
                                    _roots.scopes[-1].append(local_t2p_l2143_af3c324277_1042)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1044 = local_t2p_l2141_f343ed8047_1020
                                    value_1045 = _Cell(value_1044)
                                    _stmt_stack[-1].append(value_1045)
                                    value_1046 = local_t2p_l2142_9ddc4df635_1023
                                    value_1047 = _Cell(value_1046)
                                    _stmt_stack[-1].append(value_1047)
                                    value_1048 = local_t2p_l2143_af3c324277_1042
                                    value_1049 = _Cell(value_1048)
                                    _stmt_stack[-1].append(value_1049)
                                    value_1050 = _Cell(True)
                                    _stmt_stack[-1].append(value_1050)
                                    value_1051 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSetKeyMode_343174____3c1e598593(state, value_1045, value_1047, value_1049, value_1050)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1052 = local_t2p_l2143_af3c324277_1042
                                value_1053 = value_1052
                            value_1054 = _roots.keep(value_1053)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_1055)
                raise _Return(value_1055)
            except (_Return, _Thrown) as _stmt_error:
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
