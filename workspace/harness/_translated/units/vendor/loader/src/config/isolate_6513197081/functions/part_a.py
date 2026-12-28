# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8b75363cc5 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8b75363cc5(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, local_t2p_l128_3a025aedb1_3):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8b75363cc5"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8b75363cc5, unit_4e9905632483
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8b75363cc5:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8b75363cc5 = True
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, local_t2p_l128_3a025aedb1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l125_dfc203f750_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l127_ca7e0756c7_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l126_a538c967b7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__5aca07d979(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__068a912d05 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__068a912d05(state, local_t2p_l216_8c17a7d239_0, local_t2p_l217_b4ca42f6f8_1, local_t2p_l218_d0778f7314_2, local_t2p_l219_02df5149c4_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__068a912d05"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__068a912d05, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__068a912d05:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__068a912d05 = True
    with state._heap.frame(state, (local_t2p_l216_8c17a7d239_0, local_t2p_l217_b4ca42f6f8_1, local_t2p_l218_d0778f7314_2, local_t2p_l219_02df5149c4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l219_02df5149c4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad9111ca50 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ad9111ca50(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ad9111ca50"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad9111ca50, unit_1ff4e8910549, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad9111ca50:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad9111ca50 = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l271_bf8de92c10_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l269_2fffba3d24_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l271_bf8de92c10_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l268_7121389634_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l269_2fffba3d24_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l270_e75ef8568a_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_1aae260824799b(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_20(value_23, value_25, value_27)
                    return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_20(value_15, value_17, value_19))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e(state, local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1, local_t2p_l310_3975a271aa_2, local_t2p_l311_53ad2dc0e0_3, local_t2p_l312_ab6f8b126c_4, local_t2p_l313_f74b5ddcdd_5):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e, unit_071aeabe392c, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_c as unit_071aeabe392c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e738c3508e = True
    with state._heap.frame(state, (local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1, local_t2p_l310_3975a271aa_2, local_t2p_l311_53ad2dc0e0_3, local_t2p_l312_ab6f8b126c_4, local_t2p_l313_f74b5ddcdd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l308_3e54626ab3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l309_1a90556cb8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l313_f74b5ddcdd_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l310_3975a271aa_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l311_53ad2dc0e0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l313_f74b5ddcdd_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l313_f74b5ddcdd_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__4fd6b405e0(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8bf765f39e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8bf765f39e(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8bf765f39e"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8bf765f39e, unit_a28d0c353178, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8bf765f39e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8bf765f39e = True
    with state._heap.frame(state, (local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l368_362cc58a57_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("impl_4236")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("impl")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l368_362cc58a57_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l365_dc11485d25_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l366_a68c10f84e_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l367_14d9630820_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_1aae260824799b(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        return value_19(value_22, value_24, value_26)
                    return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__b8f74a00f3), (state, capture0, capture1, capture2,))
                value_27 = _roots.keep(value_19(value_14, value_16, value_18))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__cadc8a39fe = False
def fn_vendor_loader_src_config_isolate_ts_t2p__cadc8a39fe(state, local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2, local_t2p_l372_e9c71ca793_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__cadc8a39fe"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cadc8a39fe, unit_22d61b347086, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cadc8a39fe:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cadc8a39fe = True
    with state._heap.frame(state, (local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2, local_t2p_l372_e9c71ca793_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l372_e9c71ca793_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("flag2_4191")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l372_e9c71ca793_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l372_e9c71ca793_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l369_94f30f14f9_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l370_2b87c65c33_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l371_6ecd3c440e_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__cd0681a3fe(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_1aae260824799b(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__cd0681a3fe, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__cd0681a3fe), (state, capture0, capture1, capture2,))
                value_29 = _roots.keep(value_21(value_16, value_18, value_20))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_30)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ce3dbbcf87 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ce3dbbcf87(state, local_t2p_l381_1f63369ed3_0, local_t2p_l382_eec980ca0d_1, local_t2p_l383_c3ad26a57c_2, local_t2p_l384_0b8bfe78f7_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ce3dbbcf87"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ce3dbbcf87, unit_22d61b347086, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ce3dbbcf87:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ce3dbbcf87 = True
    with state._heap.frame(state, (local_t2p_l381_1f63369ed3_0, local_t2p_l382_eec980ca0d_1, local_t2p_l383_c3ad26a57c_2, local_t2p_l384_0b8bfe78f7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l384_0b8bfe78f7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l384_0b8bfe78f7_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:4165:4197:arrayPattern")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(2.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDestructureGet_390229___c5596502b1(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l384_0b8bfe78f7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l381_1f63369ed3_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l382_eec980ca0d_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l383_c3ad26a57c_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__9d00073516(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_1aae260824799b(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_24(value_27, value_29, value_31)
                    return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__9d00073516, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__9d00073516), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_24(value_19, value_21, value_23))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a913efc387 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a913efc387(state, local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2, local_t2p_l479_05409d6a8c_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a913efc387"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a913efc387, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a913efc387:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a913efc387 = True
    with state._heap.frame(state, (local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2, local_t2p_l479_05409d6a8c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l479_05409d6a8c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l476_ffeb3cef7b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l477_c38470c0d3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l478_ae37251f97_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_vendor_loader_src_config_isolate_ts_t2p__d463061146(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_1aae260824799b(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_13(value_16, value_18, value_20)
                    return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__d463061146, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__d463061146), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_13(value_8, value_10, value_12))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(0.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_6, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0(state, local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, local_t2p_l511_fda375da5f_2, local_t2p_l512_06d1e42187_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0, unit_5e7fb6711d90, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_3 as unit_5e7fb6711d90
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0 = True
    with state._heap.frame(state, (local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, local_t2p_l511_fda375da5f_2, local_t2p_l512_06d1e42187_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l512_06d1e42187_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l509_30ff9f5cf5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l510_f728cb540b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l511_fda375da5f_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__b5a2cfd22c(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_1aae260824799b(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_13(value_16, value_18, value_20)
                    return _Function(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__b5a2cfd22c, invoke, clone, state._function_code(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__b5a2cfd22c), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_13(value_8, value_10, value_12))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea17f21803 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ea17f21803(state, local_t2p_l513_e75f8ec5d5_0, local_t2p_l514_a1b60fd3d9_1, local_t2p_l515_5a7553e71f_2, local_t2p_l516_ae30b01bc5_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ea17f21803"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea17f21803, unit_a28d0c353178, unit_b9779561961f, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea17f21803:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ea17f21803 = True
    with state._heap.frame(state, (local_t2p_l513_e75f8ec5d5_0, local_t2p_l514_a1b60fd3d9_1, local_t2p_l515_5a7553e71f_2, local_t2p_l516_ae30b01bc5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l516_ae30b01bc5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l516_ae30b01bc5_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l513_e75f8ec5d5_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l514_a1b60fd3d9_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l515_5a7553e71f_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_1aae260824799b(value_19, True)
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture2.get()
                                value_25 = _Cell(value_24)
                                return value_18(value_21, value_23, value_25)
                            return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__5258af16b0), (state, capture0, capture1, capture2,))
                        value_26 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l516_ae30b01bc5_3.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l513_e75f8ec5d5_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l514_a1b60fd3d9_1.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l515_5a7553e71f_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__a433b584cd(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_1aae260824799b(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                return value_37(value_40, value_42, value_44)
                            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__a433b584cd, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__a433b584cd), (state, capture0, capture1, capture2,))
                        value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_46)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d463061146 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d463061146(state, local_t2p_l628_7e537a3793_0, local_t2p_l629_84820646ce_1, local_t2p_l630_3cf3c6f06c_2, local_t2p_l631_a651988f89_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d463061146"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d463061146, unit_4e9905632483, unit_a28d0c353178, unit_b9779561961f, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d463061146:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d463061146 = True
    with state._heap.frame(state, (local_t2p_l628_7e537a3793_0, local_t2p_l629_84820646ce_1, local_t2p_l630_3cf3c6f06c_2, local_t2p_l631_a651988f89_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l631_a651988f89_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:3025:3721:forIn")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForInNext_313329____88e06b893e(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l631_a651988f89_3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l628_7e537a3793_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l629_84820646ce_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l630_3cf3c6f06c_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        def value_19(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_20 = capture0.get()
                                value_21 = _storage._copy_1aae260824799b(value_20, True)
                                value_22 = _Cell(value_21)
                                value_23 = capture1.get()
                                value_24 = _Cell(value_23)
                                value_25 = capture2.get()
                                value_26 = _Cell(value_25)
                                return value_19(value_22, value_24, value_26)
                            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__62427f47a3), (state, capture0, capture1, capture2,))
                        value_27 = _roots.keep(value_19(value_14, value_16, value_18))
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l631_a651988f89_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l628_7e537a3793_0.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l629_84820646ce_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l630_3cf3c6f06c_2.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        def value_38(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__ae37613f91(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _storage._copy_1aae260824799b(value_39, True)
                                value_41 = _Cell(value_40)
                                value_42 = capture1.get()
                                value_43 = _Cell(value_42)
                                value_44 = capture2.get()
                                value_45 = _Cell(value_44)
                                return value_38(value_41, value_43, value_45)
                            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__ae37613f91, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__ae37613f91), (state, capture0, capture1, capture2,))
                        value_46 = _roots.keep(value_38(value_33, value_35, value_37))
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_47)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__76ec852595 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__76ec852595(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__76ec852595"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__76ec852595, unit_0855831083a6, unit_978244ecfe9e
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__76ec852595:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__76ec852595 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_loader_src_config_isolate_ts:1656")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isolate")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__92cae73479(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__92cae73479, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__92cae73479), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_3ebdab37b0(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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
