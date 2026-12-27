# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_async_1100_1163_1179__61b44528f7 = False
def fn_resource_0_mjs_t2p_async_1100_1163_1179__61b44528f7(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1163_1179__61b44528f7"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1163_1179__61b44528f7, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1163_1179__61b44528f7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_async_1100_1163_1179__61b44528f7 = True
    with state._heap.frame(state, (local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l168_b0cb593167_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l168_b0cb593167_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("factory_1127")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = 0.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_12,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_14)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_11, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l168_b0cb593167_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l165_e9f40e69ab_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l166_17780fbaaa_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l167_539316a31d_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        return value_30(value_32, value_34, value_36)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_1100_1160_1320__0366a9b8dd), (state, capture0, capture1, capture2,))
                value_37 = _roots.keep(value_30(value_25, value_27, value_29))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_1100_1107_1111__67d854e091 = False
def fn_resource_0_mjs_t2p_async_1100_1107_1111__67d854e091(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1107_1111__67d854e091"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1107_1111__67d854e091, unit_a28d0c353178, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1107_1111__67d854e091:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_async_1100_1107_1111__67d854e091 = True
    with state._heap.frame(state, (local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l196_c7afb23433_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("name_1107")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l196_c7afb23433_3.get()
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
                value_13 = local_t2p_l196_c7afb23433_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l193_447a231ebb_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l194_cfeac37c04_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l195_c327a541d6_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_1100_1112_1119__aaf47c0dda(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_1100_1112_1119__aaf47c0dda, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_1100_1112_1119__aaf47c0dda), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5529_6368__511d49e6cb = False
def fn_resource_0_mjs_t2p_async_5497_5529_6368__511d49e6cb(state, local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, local_t2p_l296_e9b6d1fa5b_2, local_t2p_l297_2848b409cc_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5529_6368__511d49e6cb"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5529_6368__511d49e6cb, unit_2a4ff9200202, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5529_6368__511d49e6cb:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_5529_6368__511d49e6cb = True
    with state._heap.frame(state, (local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, local_t2p_l296_e9b6d1fa5b_2, local_t2p_l297_2848b409cc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l297_2848b409cc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l294_45012bf809_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l295_2000fa4f39_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l296_e9b6d1fa5b_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture2.get()
                        value_19 = _Cell(value_18)
                        return value_13(value_15, value_17, value_19)
                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8), (state, capture0, capture1, capture2,))
                value_20 = _roots.keep(value_13(value_8, value_10, value_12))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_6, value_21, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5797_5829__71da10dea6 = False
def fn_resource_0_mjs_t2p_async_5497_5797_5829__71da10dea6(state, local_t2p_l391_0a6d4143c5_0, local_t2p_l392_0156687b58_1, local_t2p_l393_684f42a4bb_2, local_t2p_l394_ee865972b1_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5797_5829__71da10dea6"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5797_5829__71da10dea6, unit_2a4ff9200202, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5797_5829__71da10dea6:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_5797_5829__71da10dea6 = True
    with state._heap.frame(state, (local_t2p_l391_0a6d4143c5_0, local_t2p_l392_0156687b58_1, local_t2p_l393_684f42a4bb_2, local_t2p_l394_ee865972b1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l393_684f42a4bb_2.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("body")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l395_a63f6b0a08_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l395_a63f6b0a08_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "append"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l396_9ca710b6bd_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l396_9ca710b6bd_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l395_a63f6b0a08_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l396_9ca710b6bd_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l397_42544d1d8d_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l397_42544d1d8d_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l395_a63f6b0a08_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l396_9ca710b6bd_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l394_ee865972b1_3.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("frame_5523")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_35], 1))
                            local_t2p_l398_6356d2a8f4_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l398_6356d2a8f4_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l394_ee865972b1_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l391_0a6d4143c5_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l392_0156687b58_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l393_684f42a4bb_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _Cell(value_56)
                        return value_51(value_53, value_55, value_57)
                    return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f), (state, capture0, capture1, capture2,))
                value_58 = _roots.keep(value_51(value_46, value_48, value_50))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f = False
def fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f(state, local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1, local_t2p_l465_674f3ec0aa_2, local_t2p_l466_b2a921a891_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f, unit_891d62c5f64a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_5529_6368__e9982d663f = True
    with state._heap.frame(state, (local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1, local_t2p_l465_674f3ec0aa_2, local_t2p_l466_b2a921a891_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l466_b2a921a891_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l463_04970c883d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l464_06b95a23fa_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l465_674f3ec0aa_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture2.get()
                        value_19 = _Cell(value_18)
                        return value_13(value_15, value_17, value_19)
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287), (state, capture0, capture1, capture2,))
                value_20 = _roots.keep(value_13(value_8, value_10, value_12))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_6, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l466_b2a921a891_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l463_04970c883d_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l464_06b95a23fa_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l465_674f3ec0aa_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        return value_31(value_33, value_35, value_37)
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b), (state, capture0, capture1, capture2,))
                value_38 = _roots.keep(value_31(value_26, value_28, value_30))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2395_3128__a2b001bb55 = False
def fn_resource_0_mjs_t2p_async_2401_2395_3128__a2b001bb55(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2395_3128__a2b001bb55"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2395_3128__a2b001bb55, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2395_3128__a2b001bb55:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_2401_2395_3128__a2b001bb55 = True
    with state._heap.frame(state, (local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l525_a3d70e171d_3.get()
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

_linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__f2278d2c40 = False
def fn_resource_0_mjs_t2p_async_2401_2928_2933__f2278d2c40(state, local_t2p_l552_26016538c9_0, local_t2p_l553_2a47907632_1, local_t2p_l554_0f472eb6b2_2, local_t2p_l555_dfdcbc3755_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2928_2933__f2278d2c40"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__f2278d2c40, unit_48257737a064, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__f2278d2c40:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2928_2933__f2278d2c40 = True
    with state._heap.frame(state, (local_t2p_l552_26016538c9_0, local_t2p_l553_2a47907632_1, local_t2p_l554_0f472eb6b2_2, local_t2p_l555_dfdcbc3755_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l555_dfdcbc3755_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_2928")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("cause")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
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
                value_11 = local_t2p_l555_dfdcbc3755_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l552_26016538c9_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l553_2a47907632_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l554_0f472eb6b2_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_async_2401_2928_2933__01dff4b322), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_19(value_14, value_16, value_18))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2689_2740__82e2b9f713 = False
def fn_resource_0_mjs_t2p_async_2401_2689_2740__82e2b9f713(state, local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2689_2740__82e2b9f713"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2689_2740__82e2b9f713, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2689_2740__82e2b9f713:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_async_2401_2689_2740__82e2b9f713 = True
    with state._heap.frame(state, (local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l610_8fcb7e5587_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Error")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = "ScriptRealm globals are not extensible"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l611_023b6f0a0f_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l611_023b6f0a0f_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_10, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l610_8fcb7e5587_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l607_d1388aeabe_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l608_0813a5c274_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l609_8eb6f84026_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2683_2741__4232f01460(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        return value_30(value_32, value_34, value_36)
                    return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2683_2741__4232f01460, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2683_2741__4232f01460), (state, capture0, capture1, capture2,))
                value_37 = _roots.keep(value_30(value_25, value_27, value_29))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_38)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664 = False
def fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664(state, local_t2p_l654_678a640f03_0, local_t2p_l655_353af15445_1, local_t2p_l656_cd98ff9fb5_2, local_t2p_l657_7d4f4a1a81_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664, unit_48257737a064, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664 = True
    with state._heap.frame(state, (local_t2p_l654_678a640f03_0, local_t2p_l655_353af15445_1, local_t2p_l656_cd98ff9fb5_2, local_t2p_l657_7d4f4a1a81_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l657_7d4f4a1a81_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l657_7d4f4a1a81_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:2496:2502:arrayPattern")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_11, value_12)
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
                value_16 = local_t2p_l657_7d4f4a1a81_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l654_678a640f03_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l655_353af15445_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l656_cd98ff9fb5_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _Cell(value_29)
                        return value_24(value_26, value_28, value_30)
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_async_2401_2497_2501__4185846270), (state, capture0, capture1, capture2,))
                value_31 = _roots.keep(value_24(value_19, value_21, value_23))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2418_2444__a7960f0e8f = False
def fn_resource_0_mjs_t2p_async_2401_2418_2444__a7960f0e8f(state, local_t2p_l710_4392852b6a_0, local_t2p_l711_e6ca9a797e_1, local_t2p_l712_bf83713cf2_2, local_t2p_l713_5ca124dbfe_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2418_2444__a7960f0e8f"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2418_2444__a7960f0e8f, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2418_2444__a7960f0e8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2418_2444__a7960f0e8f = True
    with state._heap.frame(state, (local_t2p_l710_4392852b6a_0, local_t2p_l711_e6ca9a797e_1, local_t2p_l712_bf83713cf2_2, local_t2p_l713_5ca124dbfe_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l713_5ca124dbfe_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l714_8cfc59fefb_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l714_8cfc59fefb_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l714_8cfc59fefb_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "assertLive"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l715_cfe8407563_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l715_cfe8407563_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l714_8cfc59fefb_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l715_cfe8407563_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l716_627dc18c6e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l716_627dc18c6e_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l716_627dc18c6e_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l714_8cfc59fefb_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l715_cfe8407563_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = "expose"
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l717_52e2ccf3b4_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l717_52e2ccf3b4_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l713_5ca124dbfe_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l710_4392852b6a_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l711_e6ca9a797e_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l712_bf83713cf2_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2444_3127__c36a8430cf(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture1.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture2.get()
                        value_52 = _Cell(value_51)
                        return value_46(value_48, value_50, value_52)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2444_3127__c36a8430cf, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_2401_2444_3127__c36a8430cf), (state, capture0, capture1, capture2,))
                value_53 = _roots.keep(value_46(value_41, value_43, value_45))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_54)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_3468____040caac560 = False
def fn_resource_0_mjs_t2p_call_3468____040caac560(state, local_t2p_l782_9fb05ece17_0, local_t2p_l783_2669cbf378_1, local_t2p_l784_c1f4f6aa18_2, local_t2p_l785_e1d90031cb_3, local_t2p_l786_6ad99cade3_4, local_t2p_l787_046bc2e8f1_5, local_t2p_l788_cc7389185a_6, local_t2p_l789_b9b5eeef75_7, local_t2p_l790_c854a6275b_8, local_t2p_l791_77a3dcc44d_9, local_t2p_l792_e80decd9ae_10, local_t2p_l793_344a959441_11, local_t2p_l794_27b0d47a26_12, local_t2p_l795_04ea3e215e_13):
    "Generated function: fn_resource_0_mjs_t2p_call_3468____040caac560"
    global _linked_fn_resource_0_mjs_t2p_call_3468____040caac560, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_3468____040caac560:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_3468____040caac560 = True
    with state._heap.frame(state, (local_t2p_l782_9fb05ece17_0, local_t2p_l783_2669cbf378_1, local_t2p_l784_c1f4f6aa18_2, local_t2p_l785_e1d90031cb_3, local_t2p_l786_6ad99cade3_4, local_t2p_l787_046bc2e8f1_5, local_t2p_l788_cc7389185a_6, local_t2p_l789_b9b5eeef75_7, local_t2p_l790_c854a6275b_8, local_t2p_l791_77a3dcc44d_9, local_t2p_l792_e80decd9ae_10, local_t2p_l793_344a959441_11, local_t2p_l794_27b0d47a26_12, local_t2p_l795_04ea3e215e_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l782_9fb05ece17_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l783_2669cbf378_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l784_c1f4f6aa18_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l785_e1d90031cb_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l786_6ad99cade3_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l787_046bc2e8f1_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l788_cc7389185a_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l789_b9b5eeef75_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l790_c854a6275b_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l791_77a3dcc44d_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l795_04ea3e215e_13.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l792_e80decd9ae_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l793_344a959441_11.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l795_04ea3e215e_13.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_3468____527b5ff98a(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_45)
                _stmt_stack[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425 = False
def fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425(state, local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1, local_t2p_l944_216d3a158f_2, local_t2p_l945_8ae1cd3c16_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425 = True
    with state._heap.frame(state, (local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1, local_t2p_l944_216d3a158f_2, local_t2p_l945_8ae1cd3c16_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l945_8ae1cd3c16_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l945_8ae1cd3c16_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3150_3188__84a8dda051 = False
def fn_resource_0_mjs_t2p_async_3134_3150_3188__84a8dda051(state, local_t2p_l984_4cbc439eff_0, local_t2p_l985_b7ab385b8e_1, local_t2p_l986_7abf4359b2_2, local_t2p_l987_128bf4d0e4_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3150_3188__84a8dda051"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3150_3188__84a8dda051, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3150_3188__84a8dda051:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_async_3134_3150_3188__84a8dda051 = True
    with state._heap.frame(state, (local_t2p_l984_4cbc439eff_0, local_t2p_l985_b7ab385b8e_1, local_t2p_l986_7abf4359b2_2, local_t2p_l987_128bf4d0e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l987_128bf4d0e4_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l988_22dce53925_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l988_22dce53925_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l988_22dce53925_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "assertLive"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l989_7163d6439f_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l989_7163d6439f_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l988_22dce53925_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l989_7163d6439f_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l990_71e5d6f3a1_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l990_71e5d6f3a1_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l990_71e5d6f3a1_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l988_22dce53925_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l989_7163d6439f_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = "execute"
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l987_128bf4d0e4_3.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("script_3142")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("url")
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_30, value_38], 2))
                            local_t2p_l991_c63456b38a_39 = _roots.bind(_Cell(value_39))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l991_c63456b38a_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l987_128bf4d0e4_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l984_4cbc439eff_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l985_b7ab385b8e_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l986_7abf4359b2_2.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                def value_54(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_fbeb2080251a.fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_55 = capture0.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture1.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture2.get()
                        value_60 = _Cell(value_59)
                        return value_54(value_56, value_58, value_60)
                    return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_async_3134_3192_3195__3e21ec91b5), (state, capture0, capture1, capture2,))
                value_61 = _roots.keep(value_54(value_49, value_51, value_53))
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_47, value_62)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_5158____70ee650abc = False
def fn_resource_0_mjs_t2p_call_5158____70ee650abc(state, local_t2p_l1108_afe448de57_0, local_t2p_l1109_d7d3661532_1, local_t2p_l1110_fb1984120f_2, local_t2p_l1111_d7942d751b_3, local_t2p_l1112_37cf3d75dc_4):
    "Generated function: fn_resource_0_mjs_t2p_call_5158____70ee650abc"
    global _linked_fn_resource_0_mjs_t2p_call_5158____70ee650abc, unit_891d62c5f64a, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_5158____70ee650abc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_5158____70ee650abc = True
    with state._heap.frame(state, (local_t2p_l1108_afe448de57_0, local_t2p_l1109_d7d3661532_1, local_t2p_l1110_fb1984120f_2, local_t2p_l1111_d7942d751b_3, local_t2p_l1112_37cf3d75dc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1108_afe448de57_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1109_d7d3661532_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1110_fb1984120f_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1111_d7942d751b_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1112_37cf3d75dc_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1112_37cf3d75dc_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_method_5158____ef210e0fce(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_ctor_1987____55c0a0cebb = False
def fn_resource_0_mjs_t2p_ctor_1987____55c0a0cebb(state, local_t2p_l1128_a1f5f07b7e_0, local_t2p_l1129_24b8944fa4_1, local_t2p_l1130_1245eab668_2, local_t2p_l1131_ecf8788dfa_3, local_t2p_l1132_4570ac54ee_4, local_t2p_l1133_0ef4a9882e_5, local_t2p_l1134_0760a10d62_6, local_t2p_l1135_2adecf0759_7, local_t2p_l1136_47c7ec5d96_8, local_t2p_l1137_12b0df9f81_9):
    "Generated function: fn_resource_0_mjs_t2p_ctor_1987____55c0a0cebb"
    global _linked_fn_resource_0_mjs_t2p_ctor_1987____55c0a0cebb, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_ctor_1987____55c0a0cebb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_ctor_1987____55c0a0cebb = True
    with state._heap.frame(state, (local_t2p_l1128_a1f5f07b7e_0, local_t2p_l1129_24b8944fa4_1, local_t2p_l1130_1245eab668_2, local_t2p_l1131_ecf8788dfa_3, local_t2p_l1132_4570ac54ee_4, local_t2p_l1133_0ef4a9882e_5, local_t2p_l1134_0760a10d62_6, local_t2p_l1135_2adecf0759_7, local_t2p_l1136_47c7ec5d96_8, local_t2p_l1137_12b0df9f81_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("frame")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_12, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("window")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_18, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("document")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_24, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("pageDocument")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_30, value_31, value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("options")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_36, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("id")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_42, value_43, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("closed")
                _stmt_stack[-1].append(value_49)
                value_50 = False
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_50,))
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_48, value_49, value_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("disposal")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_55, value_56, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("pending")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("Set")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(True)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        value_67 = _Vector([], 0)
                        local_t2p_l1138_803c20f5a9_67 = _roots.bind(_Cell(value_67))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = _roots.keep(local_t2p_l1138_803c20f5a9_67)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_66, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_61, value_62, value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l1131_ecf8788dfa_3.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("abort")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_76, value_77, value_79)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_81 = local_t2p_l1131_ecf8788dfa_3.get()
                        local_t2p_l1139_adc0719576_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l1139_adc0719576_81)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_83 = "frame"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_83,))
                        local_t2p_l1140_d1dba124eb_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l1140_d1dba124eb_84)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_86 = local_t2p_l1132_4570ac54ee_4.get()
                            local_t2p_l1141_7fa8b14fcb_86 = value_86
                            _roots.scopes[-1].append(local_t2p_l1141_7fa8b14fcb_86)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l1139_adc0719576_81
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l1140_d1dba124eb_84
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l1141_7fa8b14fcb_86
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(True)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_89, value_91, value_93, value_94)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_96 = local_t2p_l1141_7fa8b14fcb_86
                        value_97 = value_96
                    value_98 = _roots.keep(value_97)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = local_t2p_l1131_ecf8788dfa_3.get()
                        local_t2p_l1142_1894439895_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l1142_1894439895_99)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_101 = "window"
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_101,))
                        local_t2p_l1143_8eebfb4069_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l1143_8eebfb4069_102)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_104 = local_t2p_l1133_0ef4a9882e_5.get()
                            local_t2p_l1144_c87b11c899_104 = value_104
                            _roots.scopes[-1].append(local_t2p_l1144_c87b11c899_104)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_106 = local_t2p_l1142_1894439895_99
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l1143_8eebfb4069_102
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = local_t2p_l1144_c87b11c899_104
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(True)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_107, value_109, value_111, value_112)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_114 = local_t2p_l1144_c87b11c899_104
                        value_115 = value_114
                    value_116 = _roots.keep(value_115)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_117 = local_t2p_l1131_ecf8788dfa_3.get()
                        local_t2p_l1145_410750a4d8_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l1145_410750a4d8_117)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_119 = "document"
                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_119,))
                        local_t2p_l1146_cfff42b6f7_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l1146_cfff42b6f7_120)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_122 = local_t2p_l1134_0760a10d62_6.get()
                            local_t2p_l1147_0f0441cc3f_122 = value_122
                            _roots.scopes[-1].append(local_t2p_l1147_0f0441cc3f_122)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_124 = local_t2p_l1145_410750a4d8_117
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l1146_cfff42b6f7_120
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l1147_0f0441cc3f_122
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(True)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_125, value_127, value_129, value_130)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = local_t2p_l1147_0f0441cc3f_122
                        value_133 = value_132
                    value_134 = _roots.keep(value_133)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_135 = local_t2p_l1131_ecf8788dfa_3.get()
                        local_t2p_l1148_47a2de92d5_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l1148_47a2de92d5_135)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_137 = "pageDocument"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_137,))
                        local_t2p_l1149_9821e3a5c3_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l1149_9821e3a5c3_138)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_140 = local_t2p_l1135_2adecf0759_7.get()
                            local_t2p_l1150_5c304d2740_140 = value_140
                            _roots.scopes[-1].append(local_t2p_l1150_5c304d2740_140)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_142 = local_t2p_l1148_47a2de92d5_135
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l1149_9821e3a5c3_138
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = local_t2p_l1150_5c304d2740_140
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(True)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_143, value_145, value_147, value_148)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_150 = local_t2p_l1150_5c304d2740_140
                        value_151 = value_150
                    value_152 = _roots.keep(value_151)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_153 = local_t2p_l1131_ecf8788dfa_3.get()
                        local_t2p_l1151_df4acaaa09_153 = value_153
                        _roots.scopes[-1].append(local_t2p_l1151_df4acaaa09_153)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_155 = "options"
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_155,))
                        local_t2p_l1152_98e9b8f484_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l1152_98e9b8f484_156)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_158 = local_t2p_l1136_47c7ec5d96_8.get()
                            local_t2p_l1153_6cd3bb7472_158 = value_158
                            _roots.scopes[-1].append(local_t2p_l1153_6cd3bb7472_158)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_160 = local_t2p_l1151_df4acaaa09_153
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = local_t2p_l1152_98e9b8f484_156
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l1153_6cd3bb7472_158
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(True)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_161, value_163, value_165, value_166)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_168 = local_t2p_l1153_6cd3bb7472_158
                        value_169 = value_168
                    value_170 = _roots.keep(value_169)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_171 = local_t2p_l1136_47c7ec5d96_8.get()
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell("signal")
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_172, value_173)
                        _stmt_stack[-1].append(value_174)
                        local_t2p_l1154_e0e91b4285_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l1154_e0e91b4285_174)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_176 = local_t2p_l1154_e0e91b4285_174
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = "throwIfAborted"
                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_178,))
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_177, value_180)
                        _stmt_stack[-1].append(value_181)
                        local_t2p_l1155_4e1c5f6b6a_181 = value_181
                        _roots.scopes[-1].append(local_t2p_l1155_4e1c5f6b6a_181)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_183 = local_t2p_l1154_e0e91b4285_174
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l1155_4e1c5f6b6a_181
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_184, value_186)
                        _stmt_stack[-1].append(value_187)
                        local_t2p_l1156_b2736ff5fa_187 = value_187
                        _roots.scopes[-1].append(local_t2p_l1156_b2736ff5fa_187)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = local_t2p_l1156_b2736ff5fa_187
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = local_t2p_l1154_e0e91b4285_174
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = local_t2p_l1155_4e1c5f6b6a_181
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    with _roots.heap.scope_context:
                        try:
                            value_195 = _Vector([], 0)
                            local_t2p_l1157_6c11c070c5_195 = _roots.bind(_Cell(value_195))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_197 = _roots.keep(local_t2p_l1157_6c11c070c5_195)
                        value_198 = value_197
                    value_199 = _Cell(value_198)
                    _stmt_stack[-1].append(value_199)
                    value_200 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_190, value_192, value_194, value_199)
                    _stmt_stack[-1].append(value_200)
                    value_201 = value_200
            except (_Return, _Thrown) as _stmt_error:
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
                        value_202 = local_t2p_l1131_ecf8788dfa_3.get()
                        local_t2p_l1158_8d21511e14_202 = value_202
                        _roots.scopes[-1].append(local_t2p_l1158_8d21511e14_202)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_204 = "id"
                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_204,))
                        local_t2p_l1159_12f04476ea_205 = value_205
                        _roots.scopes[-1].append(local_t2p_l1159_12f04476ea_205)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_207 = local_t2p_l1136_47c7ec5d96_8.get()
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell("id")
                            _stmt_stack[-1].append(value_209)
                            value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_208, value_209)
                            _stmt_stack[-1].append(value_210)
                            local_t2p_l1160_6c8c034605_210 = value_210
                            _roots.scopes[-1].append(local_t2p_l1160_6c8c034605_210)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_212 = local_t2p_l1158_8d21511e14_202
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = local_t2p_l1159_12f04476ea_205
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = local_t2p_l1160_6c8c034605_210
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(True)
                            _stmt_stack[-1].append(value_218)
                            value_219 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_213, value_215, value_217, value_218)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_220 = local_t2p_l1160_6c8c034605_210
                        value_221 = value_220
                    value_222 = _roots.keep(value_221)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_223 = local_t2p_l1131_ecf8788dfa_3.get()
                        local_t2p_l1161_eed74e8b28_223 = value_223
                        _roots.scopes[-1].append(local_t2p_l1161_eed74e8b28_223)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_225 = "abort"
                        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_225,))
                        local_t2p_l1162_e6a8369cc0_226 = value_226
                        _roots.scopes[-1].append(local_t2p_l1162_e6a8369cc0_226)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_228 = _Cell("")
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(0.0)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell("()=>{this.close()}")
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell(False)
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(True)
                            _stmt_stack[-1].append(value_232)
                            value_233 = local_t2p_l1128_a1f5f07b7e_0.get()
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = local_t2p_l1131_ecf8788dfa_3.get()
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            def value_237(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_2312____63127774ca(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_238 = capture0.get()
                                    value_239 = _Cell(value_238)
                                    value_240 = capture1.get()
                                    value_241 = _storage._copy_1aae260824799b(value_240, True)
                                    value_242 = _Cell(value_241)
                                    return value_237(value_239, value_242)
                                return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_2312____63127774ca, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_2312____63127774ca), (state, capture0, capture1,))
                            value_243 = _roots.keep(value_237(value_234, value_236))
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_228, value_229, value_230, value_231, value_232, value_244)
                            _stmt_stack[-1].append(value_245)
                            local_t2p_l1163_0385e4fdb4_245 = value_245
                            _roots.scopes[-1].append(local_t2p_l1163_0385e4fdb4_245)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_247 = local_t2p_l1161_eed74e8b28_223
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = local_t2p_l1162_e6a8369cc0_226
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = local_t2p_l1163_0385e4fdb4_245
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = _Cell(True)
                            _stmt_stack[-1].append(value_253)
                            value_254 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_248, value_250, value_252, value_253)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_255 = local_t2p_l1163_0385e4fdb4_245
                        value_256 = value_255
                    value_257 = _roots.keep(value_256)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_258 = local_t2p_l1136_47c7ec5d96_8.get()
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell("signal")
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_259, value_260)
                        _stmt_stack[-1].append(value_261)
                        local_t2p_l1164_4b9bf41520_261 = value_261
                        _roots.scopes[-1].append(local_t2p_l1164_4b9bf41520_261)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_263 = local_t2p_l1164_4b9bf41520_261
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = "addEventListener"
                        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_265,))
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_264, value_267)
                        _stmt_stack[-1].append(value_268)
                        local_t2p_l1165_8bd52573a1_268 = value_268
                        _roots.scopes[-1].append(local_t2p_l1165_8bd52573a1_268)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_270 = local_t2p_l1164_4b9bf41520_261
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = local_t2p_l1165_8bd52573a1_268
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_271, value_273)
                        _stmt_stack[-1].append(value_274)
                        local_t2p_l1166_b1b476dc6f_274 = value_274
                        _roots.scopes[-1].append(local_t2p_l1166_b1b476dc6f_274)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_276 = local_t2p_l1166_b1b476dc6f_274
                    value_277 = _Cell(value_276)
                    _stmt_stack[-1].append(value_277)
                    value_278 = local_t2p_l1164_4b9bf41520_261
                    value_279 = _Cell(value_278)
                    _stmt_stack[-1].append(value_279)
                    value_280 = local_t2p_l1165_8bd52573a1_268
                    value_281 = _Cell(value_280)
                    _stmt_stack[-1].append(value_281)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_282 = "abort"
                            value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_282,))
                            _stmt_stack[-1].append(value_283)
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = local_t2p_l1131_ecf8788dfa_3.get()
                            _stmt_stack[-1].append(value_285)
                            value_286 = _Cell(value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = _Cell("abort")
                            _stmt_stack[-1].append(value_287)
                            value_288 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_286, value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_290 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_290)
                                    local_t2p_l1167_fd2efa5cf4_290 = value_290
                                    _roots.scopes[-1].append(local_t2p_l1167_fd2efa5cf4_290)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_292 = local_t2p_l1167_fd2efa5cf4_290
                                    value_293 = _Cell(value_292)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = _Cell("once")
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = True
                                    value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_295,))
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = _Cell(value_296)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_293, value_294, value_297)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_299 = local_t2p_l1167_fd2efa5cf4_290
                                value_300 = value_299
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = _roots.keep(_Vector([value_284, value_289, value_301], 3))
                            local_t2p_l1168_3f78e27409_302 = _roots.bind(_Cell(value_302))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_304 = _roots.keep(local_t2p_l1168_3f78e27409_302)
                        value_305 = value_304
                    value_306 = _Cell(value_305)
                    _stmt_stack[-1].append(value_306)
                    value_307 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_277, value_279, value_281, value_306)
                    _stmt_stack[-1].append(value_307)
                    value_308 = value_307
            except (_Return, _Thrown) as _stmt_error:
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
                value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_309)
                return value_309
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_1633____5a8fc82aaf = False
def fn_resource_0_mjs_t2p_fn_1633____5a8fc82aaf(state, local_t2p_l1181_a60fc97425_0, local_t2p_l1182_251035fd7c_1, local_t2p_l1183_8fe28f77ba_2, local_t2p_l1184_b10d0301a2_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_1633____5a8fc82aaf"
    global _linked_fn_resource_0_mjs_t2p_fn_1633____5a8fc82aaf, unit_05b0e11c6767, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a75de213592d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e8a5ae1c6959, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_1633____5a8fc82aaf:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_1633____5a8fc82aaf = True
    with state._heap.frame(state, (local_t2p_l1181_a60fc97425_0, local_t2p_l1182_251035fd7c_1, local_t2p_l1183_8fe28f77ba_2, local_t2p_l1184_b10d0301a2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("createIFrameScriptRealmFactory")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1185_7b73861719_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1185_7b73861719_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l1185_7b73861719_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = _Cell("apply")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1186_950a6d2e5f_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1186_950a6d2e5f_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l1186_950a6d2e5f_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = _Cell("module")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1187_2a81d63ded_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1187_2a81d63ded_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l1187_2a81d63ded_25
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = _Cell("exports")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1188_6e0034f751_34 = value_34
                _roots.scopes[-1].append(local_t2p_l1188_6e0034f751_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l1188_6e0034f751_34
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = _Cell("_deepseek_ai_dsh_client_script_realm_client")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l1189_3bb59b895a_43 = value_43
                _roots.scopes[-1].append(local_t2p_l1189_3bb59b895a_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = _Cell("RESERVED_BINDINGS")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l1190_7168b3a1f4_47 = value_47
                _roots.scopes[-1].append(local_t2p_l1190_7168b3a1f4_47)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = _Cell("IFrameScriptRealm")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l1191_f17017950f_51 = value_51
                _roots.scopes[-1].append(local_t2p_l1191_f17017950f_51)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l1191_f17017950f_51
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = _Cell("name")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l1192_c7aab0fa79_60 = value_60
                _roots.scopes[-1].append(local_t2p_l1192_c7aab0fa79_60)
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = _Cell("inject")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l1193_dbd913d0dd_64 = value_64
                _roots.scopes[-1].append(local_t2p_l1193_dbd913d0dd_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l1185_7b73861719_7
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("createIFrameScriptRealmFactory")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(1.0)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("function createIFrameScriptRealmFactory(options){const pageDocument=options.document;return{async create(createOptions){let frame;try{createOptions.signal.throwIfAborted();frame=pageDocument.createElement(`iframe`);frame.hidden=true;frame.tabIndex=-1;frame.setAttribute(`aria-hidden`,`true`);frame.name=`realm-iframe-${createOptions.id}`;frame.title=frame.name;frame.dataset.realm=createOptions.id;pageDocument.body.append(frame);const window=frame.contentWindow;const document=frame.contentDocument;if(window===null||document===null)throw new Error(`initial iframe document is unavailable`);document.title=frame.name;createOptions.signal.throwIfAborted();return new IFrameScriptRealm(frame,window,document,pageDocument,createOptions)}catch(cause){frame?.remove();throw new _deepseek_ai_dsh_client_script_realm_client.ScriptRealmError({stage:`create`,realmId:createOptions.id,message:`script-realms: could not create iframe ${JSON.stringify(createOptions.id)}`,cause})}}}}")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(True)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(True)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l1189_3bb59b895a_43
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l1191_f17017950f_51
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                def value_77(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_5399____4d7575059b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_78 = capture0.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture1.get()
                        value_81 = _Cell(value_80)
                        return value_77(value_79, value_81)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_5399____4d7575059b, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_5399____4d7575059b), (state, capture0, capture1,))
                value_82 = _roots.keep(value_77(value_74, value_76))
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_68, value_69, value_70, value_71, value_72, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_67, value_85)
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l1186_950a6d2e5f_16
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("apply")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(1.0)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("function apply(ctx){ctx.scriptRealms.register(`iframe`,createIFrameScriptRealmFactory({document}))}")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l1185_7b73861719_7
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                def value_96(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_a75de213592d.fn_resource_0_mjs_t2p_call_6434____496da42951(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_97 = capture0.get()
                        value_98 = _Cell(value_97)
                        return value_96(value_98)
                    return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_6434____496da42951, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_6434____496da42951), (state, capture0,))
                value_99 = _roots.keep(value_96(value_95))
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_89, value_90, value_91, value_92, value_93, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_88, value_102)
            except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l1187_2a81d63ded_25
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l1194_eb8a6869ea_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l1194_eb8a6869ea_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = local_t2p_l1194_eb8a6869ea_106
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("exports")
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_111)
                                local_t2p_l1195_3eea0226e0_111 = value_111
                                _roots.scopes[-1].append(local_t2p_l1195_3eea0226e0_111)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = local_t2p_l1195_3eea0226e0_111
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_109, value_110, value_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = local_t2p_l1194_eb8a6869ea_106
                    value_118 = value_117
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_105, value_119)
            except (_Return, _Thrown) as _stmt_error:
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
                value_121 = local_t2p_l1188_6e0034f751_34
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l1187_2a81d63ded_25
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("exports")
                _stmt_stack[-1].append(value_127)
                value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_126, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_122, value_129)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_131 = _Cell("Object")
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(True)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_131, value_132)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l1196_a0afc2fcaa_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l1196_a0afc2fcaa_133)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_135 = local_t2p_l1196_a0afc2fcaa_133
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = "defineProperty"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_137,))
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_136, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l1197_7d28133d04_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l1197_7d28133d04_140)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_142 = local_t2p_l1196_a0afc2fcaa_133
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l1197_7d28133d04_140
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_143, value_145)
                        _stmt_stack[-1].append(value_146)
                        local_t2p_l1198_5d4ea10ee2_146 = value_146
                        _roots.scopes[-1].append(local_t2p_l1198_5d4ea10ee2_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_148 = local_t2p_l1198_5d4ea10ee2_146
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l1196_a0afc2fcaa_133
                    value_151 = _Cell(value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = local_t2p_l1197_7d28133d04_140
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_154 = local_t2p_l1188_6e0034f751_34
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(True)
                            _stmt_stack[-1].append(value_159)
                            value_160 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_158, value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_162)
                            value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_161, value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_165)
                                    local_t2p_l1199_490996e109_165 = value_165
                                    _roots.scopes[-1].append(local_t2p_l1199_490996e109_165)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_167 = local_t2p_l1199_490996e109_165
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell("value")
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = "Module"
                                    value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_170,))
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_168, value_169, value_172)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_174 = local_t2p_l1199_490996e109_165
                                value_175 = value_174
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _roots.keep(_Vector([value_157, value_164, value_176], 3))
                            local_t2p_l1200_450631a926_177 = _roots.bind(_Cell(value_177))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_179 = _roots.keep(local_t2p_l1200_450631a926_177)
                        value_180 = value_179
                    value_181 = _Cell(value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_149, value_151, value_153, value_181)
                    _stmt_stack[-1].append(value_182)
                    value_183 = value_182
            except (_Return, _Thrown) as _stmt_error:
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
                value_184 = local_t2p_l1189_3bb59b895a_43
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = local_t2p_l1184_b10d0301a2_3.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                with _roots.heap.scope_context:
                    try:
                        value_190 = "@deepseek-ai/dsh-client-script-realm/client"
                        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_190,))
                        value_192 = _Cell(value_191)
                        value_193 = _Vector([value_192], 1)
                        local_t2p_l1201_bfcf2f5176_193 = _roots.bind(_Cell(value_193))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_195 = _roots.keep(local_t2p_l1201_bfcf2f5176_193)
                    value_196 = value_195
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("require")
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(True)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_187, value_189, value_197, value_198, value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_185, value_201)
            except (_Return, _Thrown) as _stmt_error:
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
                value_203 = local_t2p_l1190_7168b3a1f4_47
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("Set")
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(True)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_205, value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_209 = "window"
                                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_209,))
                                value_211 = _Cell(value_210)
                                value_212 = "document"
                                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_212,))
                                value_214 = _Cell(value_213)
                                value_215 = "parent"
                                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_215,))
                                value_217 = _Cell(value_216)
                                value_218 = "top"
                                value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_218,))
                                value_220 = _Cell(value_219)
                                value_221 = "self"
                                value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_221,))
                                value_223 = _Cell(value_222)
                                value_224 = "globalThis"
                                value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_224,))
                                value_226 = _Cell(value_225)
                                value_227 = "location"
                                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_227,))
                                value_229 = _Cell(value_228)
                                value_230 = _Vector([value_211, value_214, value_217, value_220, value_223, value_226, value_229], 7)
                                local_t2p_l1202_1dbed34ea7_230 = _roots.bind(_Cell(value_230))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_232 = _roots.keep(local_t2p_l1202_1dbed34ea7_230)
                            value_233 = value_232
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = _roots.keep(_Vector([value_236], 1))
                        local_t2p_l1203_39f90e2dc3_237 = _roots.bind(_Cell(value_237))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_239 = _roots.keep(local_t2p_l1203_39f90e2dc3_237)
                    value_240 = value_239
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_208, value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_204, value_243)
            except (_Return, _Thrown) as _stmt_error:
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
                value_245 = local_t2p_l1191_f17017950f_51
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = local_t2p_l1189_3bb59b895a_43
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = local_t2p_l1190_7168b3a1f4_47
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_class_expression_1987_ae33550b06(state, value_248, value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_246, value_252)
            except (_Return, _Thrown) as _stmt_error:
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
                value_254 = local_t2p_l1192_c7aab0fa79_60
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = "script-realm-iframe"
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_256,))
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_255, value_258)
            except (_Return, _Thrown) as _stmt_error:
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
                value_260 = local_t2p_l1193_dbd913d0dd_64
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                with _roots.heap.scope_context:
                    try:
                        value_262 = "scriptRealms"
                        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_262,))
                        value_264 = _Cell(value_263)
                        value_265 = _Vector([value_264], 1)
                        local_t2p_l1204_5d71d4aaad_265 = _roots.bind(_Cell(value_265))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_267 = _roots.keep(local_t2p_l1204_5d71d4aaad_265)
                    value_268 = value_267
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_261, value_271)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_273 = local_t2p_l1188_6e0034f751_34
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_274)
                        _stmt_stack[-1].append(value_275)
                        local_t2p_l1205_51ff5ca962_275 = value_275
                        _roots.scopes[-1].append(local_t2p_l1205_51ff5ca962_275)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_277 = "apply"
                        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_277,))
                        local_t2p_l1206_497353d60a_278 = value_278
                        _roots.scopes[-1].append(local_t2p_l1206_497353d60a_278)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_280 = local_t2p_l1186_950a6d2e5f_16
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281)
                            _stmt_stack[-1].append(value_282)
                            local_t2p_l1207_58134b0d4f_282 = value_282
                            _roots.scopes[-1].append(local_t2p_l1207_58134b0d4f_282)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_284 = local_t2p_l1205_51ff5ca962_275
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = local_t2p_l1206_497353d60a_278
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = local_t2p_l1207_58134b0d4f_282
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = _Cell(True)
                            _stmt_stack[-1].append(value_290)
                            value_291 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_285, value_287, value_289, value_290)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_292 = local_t2p_l1207_58134b0d4f_282
                        value_293 = value_292
                    value_294 = _roots.keep(value_293)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_295 = local_t2p_l1188_6e0034f751_34
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_296)
                        _stmt_stack[-1].append(value_297)
                        local_t2p_l1208_bb5100fe78_297 = value_297
                        _roots.scopes[-1].append(local_t2p_l1208_bb5100fe78_297)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_299 = "inject"
                        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_299,))
                        local_t2p_l1209_2e2e786e38_300 = value_300
                        _roots.scopes[-1].append(local_t2p_l1209_2e2e786e38_300)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_302 = local_t2p_l1193_dbd913d0dd_64
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                            _stmt_stack[-1].append(value_304)
                            local_t2p_l1210_f2562269ef_304 = value_304
                            _roots.scopes[-1].append(local_t2p_l1210_f2562269ef_304)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_306 = local_t2p_l1208_bb5100fe78_297
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = local_t2p_l1209_2e2e786e38_300
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = local_t2p_l1210_f2562269ef_304
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = _Cell(True)
                            _stmt_stack[-1].append(value_312)
                            value_313 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_307, value_309, value_311, value_312)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_314 = local_t2p_l1210_f2562269ef_304
                        value_315 = value_314
                    value_316 = _roots.keep(value_315)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_317 = local_t2p_l1188_6e0034f751_34
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318)
                        _stmt_stack[-1].append(value_319)
                        local_t2p_l1211_2004cbb1f3_319 = value_319
                        _roots.scopes[-1].append(local_t2p_l1211_2004cbb1f3_319)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_321 = "name"
                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_321,))
                        local_t2p_l1212_1a9f128058_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l1212_1a9f128058_322)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_324 = local_t2p_l1192_c7aab0fa79_60
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325)
                            _stmt_stack[-1].append(value_326)
                            local_t2p_l1213_2ffbcadcdd_326 = value_326
                            _roots.scopes[-1].append(local_t2p_l1213_2ffbcadcdd_326)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_328 = local_t2p_l1211_2004cbb1f3_319
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = local_t2p_l1212_1a9f128058_322
                            value_331 = _Cell(value_330)
                            _stmt_stack[-1].append(value_331)
                            value_332 = local_t2p_l1213_2ffbcadcdd_326
                            value_333 = _Cell(value_332)
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(True)
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_329, value_331, value_333, value_334)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_336 = local_t2p_l1213_2ffbcadcdd_326
                        value_337 = value_336
                    value_338 = _roots.keep(value_337)
            except (_Return, _Thrown) as _stmt_error:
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
                value_339 = local_t2p_l1187_2a81d63ded_25
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell("exports")
                _stmt_stack[-1].append(value_343)
                value_344 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_342, value_343)
                _stmt_stack[-1].append(value_344)
                _roots.operands[0].append(value_344)
                return value_344
            except (_Return, _Thrown) as _stmt_error:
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
                value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_345)
                return value_345
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_7129____d973c9f96b = False
def fn_resource_0_mjs_t2p_fn_7129____d973c9f96b(state, local_t2p_l1247_0bd84eebd7_0, local_t2p_l1248_b638bb0326_1, local_t2p_l1249_20ebb28f4c_2, local_t2p_l1250_b33f2a40c3_3, local_t2p_l1251_5e5d7c8318_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_7129____d973c9f96b"
    global _linked_fn_resource_0_mjs_t2p_fn_7129____d973c9f96b, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_7129____d973c9f96b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_7129____d973c9f96b = True
    with state._heap.frame(state, (local_t2p_l1247_0bd84eebd7_0, local_t2p_l1248_b638bb0326_1, local_t2p_l1249_20ebb28f4c_2, local_t2p_l1250_b33f2a40c3_3, local_t2p_l1251_5e5d7c8318_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("JSON")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1252_ccf57baf2e_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1252_ccf57baf2e_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l1252_ccf57baf2e_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "stringify"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1253_e44fae6421_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1253_e44fae6421_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l1252_ccf57baf2e_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1253_e44fae6421_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1254_322aa9bc6c_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1254_322aa9bc6c_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1254_322aa9bc6c_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1252_ccf57baf2e_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1253_e44fae6421_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1251_5e5d7c8318_4.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("options")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell("key")
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1251_5e5d7c8318_4.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("options")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("id")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_41, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _roots.keep(_Vector([value_36, value_44], 2))
                                    local_t2p_l1255_7c2e749da2_45 = _roots.bind(_Cell(value_45))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_47 = _roots.keep(local_t2p_l1255_7c2e749da2_45)
                                value_48 = value_47
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l1256_db7b8302ba_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l1256_db7b8302ba_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_7129____e91ee34d7e = False
def fn_resource_0_mjs_t2p_call_7129____e91ee34d7e(state, local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1, local_t2p_l1259_a8d27df13c_2, local_t2p_l1260_54ede439a7_3):
    "Generated function: fn_resource_0_mjs_t2p_call_7129____e91ee34d7e"
    global _linked_fn_resource_0_mjs_t2p_call_7129____e91ee34d7e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_7129____e91ee34d7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_7129____e91ee34d7e = True
    with state._heap.frame(state, (local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1, local_t2p_l1259_a8d27df13c_2, local_t2p_l1260_54ede439a7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1260_54ede439a7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1257_e4bec27cc2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1258_ee2b8dadb8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1259_a8d27df13c_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1260_54ede439a7_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_resource_0_mjs_t2p_fn_7129____d973c9f96b(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_10527____630c95bc50 = False
def fn_resource_0_mjs_t2p_fn_10527____630c95bc50(state, local_t2p_l1581_2d87df055c_0, local_t2p_l1582_c8f5bd2fef_1, local_t2p_l1583_a645ce4491_2, local_t2p_l1584_dc044e874b_3, local_t2p_l1585_321631bf4c_4, local_t2p_l1586_768e866e13_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_10527____630c95bc50"
    global _linked_fn_resource_0_mjs_t2p_fn_10527____630c95bc50, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_10527____630c95bc50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_10527____630c95bc50 = True
    with state._heap.frame(state, (local_t2p_l1581_2d87df055c_0, local_t2p_l1582_c8f5bd2fef_1, local_t2p_l1583_a645ce4491_2, local_t2p_l1584_dc044e874b_3, local_t2p_l1585_321631bf4c_4, local_t2p_l1586_768e866e13_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1582_c8f5bd2fef_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_10)
                value_12 = "at priority " + value_11
                value_13 = local_t2p_l1586_768e866e13_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("registrant")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = 0.0
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_18,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_20)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_17, value_22)
                value_24 = not (value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_27)
                if value_28:
                    value_30 = local_t2p_l1586_768e866e13_5.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell("registrant")
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_34)
                    value_36 = value_35 + ")"
                    value_37 = " (registered by " + value_36
                    value_29 = value_37
                else:
                    value_29 = ""
                value_38 = value_29 + " — register at a different priority to shadow it (lowest renders)"
                value_39 = "" + value_38
                value_40 = value_12 + value_39
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_41,))
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_11407____ea4fe23fb5 = False
def fn_resource_0_mjs_t2p_fn_11407____ea4fe23fb5(state, local_t2p_l1609_1393d963e2_0, local_t2p_l1610_c5bb484954_1, local_t2p_l1611_a7bad2e2da_2, local_t2p_l1612_1332455529_3, local_t2p_l1613_74a1aac59d_4, local_t2p_l1614_dc3e676bc8_5, local_t2p_l1615_5019fb7d16_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_11407____ea4fe23fb5"
    global _linked_fn_resource_0_mjs_t2p_fn_11407____ea4fe23fb5, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_11407____ea4fe23fb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_11407____ea4fe23fb5 = True
    with state._heap.frame(state, (local_t2p_l1609_1393d963e2_0, local_t2p_l1610_c5bb484954_1, local_t2p_l1611_a7bad2e2da_2, local_t2p_l1612_1332455529_3, local_t2p_l1613_74a1aac59d_4, local_t2p_l1614_dc3e676bc8_5, local_t2p_l1615_5019fb7d16_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1615_5019fb7d16_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("options")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("id")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1610_c5bb484954_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("id")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_15, value_20)
                        value_22 = value_21
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1616_53e1bde191_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1616_53e1bde191_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l1616_53e1bde191_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_26)
                    if value_27:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l1615_5019fb7d16_6.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("options")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("priority")
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l1617_f1611a09e7_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l1617_f1611a09e7_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l1617_f1611a09e7_35
                            value_38 = value_37.tag
                            value_39 = value_38 == 0
                            value_40 = value_39
                            if not value_39:
                                value_41 = local_t2p_l1617_f1611a09e7_35
                                value_42 = value_41.tag
                                value_43 = value_42 == 1
                                value_40 = value_43
                            if value_40:
                                value_45 = 0.0
                                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_45,))
                                _stmt_stack[-1].append(value_46)
                                value_44 = value_46
                            else:
                                value_47 = local_t2p_l1617_f1611a09e7_35
                                value_44 = value_47
                            value_48 = _roots.keep(value_44)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l1611_a7bad2e2da_2.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_49, value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_28 = value_56
                    else:
                        value_57 = local_t2p_l1616_53e1bde191_23
                        value_28 = value_57
                    value_58 = _roots.keep(value_28)
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_15449____c9ee4b2755 = False
def fn_resource_0_mjs_t2p_fn_15449____c9ee4b2755(state, local_t2p_l2054_6957ba8b43_0, local_t2p_l2055_903339b70d_1, local_t2p_l2056_5152425bb9_2, local_t2p_l2057_144e9cf091_3, local_t2p_l2058_19d22b17ee_4, local_t2p_l2059_8a28fed5bd_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_15449____c9ee4b2755"
    global _linked_fn_resource_0_mjs_t2p_fn_15449____c9ee4b2755, unit_3d0c4d3b503e, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_15449____c9ee4b2755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_15449____c9ee4b2755 = True
    with state._heap.frame(state, (local_t2p_l2054_6957ba8b43_0, local_t2p_l2055_903339b70d_1, local_t2p_l2056_5152425bb9_2, local_t2p_l2057_144e9cf091_3, local_t2p_l2058_19d22b17ee_4, local_t2p_l2059_8a28fed5bd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2059_8a28fed5bd_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2060_27627d0809_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l2061_8bd6a5e5f5_10 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_12 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l2060_27627d0809_9.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l2061_8bd6a5e5f5_10.value = value_17
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_13:
                                if value_13.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2062_97c7cb64ef_17 = _roots.bind(_Cell(value_13.value))
                                        with _roots.heap.statement_context:
                                            value_19 = None
                                            try:
                                                try:
                                                    def value_21():
                                                        with _roots.heap.statement_context:
                                                            value_22 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_24 = local_t2p_l2060_27627d0809_9.get()
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = _Cell(value_24)
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_25)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2063_eb7db15486_26 = _roots.bind(_Cell(value_23.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_23:
                                                                value_22 = value_23
                                                            if not isinstance(value_22, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_22):
                                                                        pass
                                                                except BaseException as value_23:
                                                                    value_22 = value_23
                                                            if value_22 is not None:
                                                                raise value_22
                                                    value_21()
                                                except _Thrown as value_20:
                                                    if value_20.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2064_4787004fb5_27 = _roots.bind(_Cell(value_20.value))
                                                    else:
                                                        raise
                                            except BaseException as value_20:
                                                value_19 = value_20
                                            if not isinstance(value_19, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_19):
                                                        pass
                                                except BaseException as value_20:
                                                    value_19 = value_20
                                            if value_19 is not None:
                                                raise value_19
                                        _stmt_stack.append([])
                                        try:
                                            value_29 = local_t2p_l2062_97c7cb64ef_17.get()
                                            _stmt_stack[-1].append(value_29)
                                            raise _Thrown("_exception_1aae260824799b", value_29, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_13:
                            value_12 = value_13
                        if not isinstance(value_12, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_12):
                                    pass
                            except BaseException as value_13:
                                value_12 = value_13
                        if value_12 is not None:
                            raise value_12
                    value_30 = local_t2p_l2061_8bd6a5e5f5_10.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30
                local_t2p_l2065_f818bd569b_31 = value_31
                _roots.scopes[-1].append(local_t2p_l2065_f818bd569b_31)
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l2060_27627d0809_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = local_t2p_l2065_f818bd569b_31
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("spec")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        with _roots.heap.scope_context:
                            try:
                                value_42 = 0.0
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_42,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_44)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_41, value_46)
                        value_48 = not (value_47)
                        value_49 = value_48
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l2066_d5a66c5a64_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l2066_d5a66c5a64_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l2066_d5a66c5a64_50
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_53)
                    if value_54:
                        value_56 = local_t2p_l2065_f818bd569b_31
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("parent")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l2055_903339b70d_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_60, value_62)
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_55 = value_65
                    else:
                        value_66 = local_t2p_l2066_d5a66c5a64_50
                        value_55 = value_66
                    value_67 = _roots.keep(value_55)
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

_linked_fn_resource_0_mjs_t2p_fn_16104____356a6f92f3 = False
def fn_resource_0_mjs_t2p_fn_16104____356a6f92f3(state, local_t2p_l2227_2bd3d90331_0, local_t2p_l2228_f8682416b5_1, local_t2p_l2229_0b4e5c2943_2, local_t2p_l2230_93866a0b9b_3, local_t2p_l2231_9b2a490b24_4, local_t2p_l2232_404e9e3f0f_5, local_t2p_l2233_2bdeed0a57_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_16104____356a6f92f3"
    global _linked_fn_resource_0_mjs_t2p_fn_16104____356a6f92f3, unit_05b0e11c6767, unit_232313f05355, unit_3d0c4d3b503e, unit_48257737a064, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_16104____356a6f92f3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_16104____356a6f92f3 = True
    with state._heap.frame(state, (local_t2p_l2227_2bd3d90331_0, local_t2p_l2228_f8682416b5_1, local_t2p_l2229_0b4e5c2943_2, local_t2p_l2230_93866a0b9b_3, local_t2p_l2231_9b2a490b24_4, local_t2p_l2232_404e9e3f0f_5, local_t2p_l2233_2bdeed0a57_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("definition")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2234_5f94661316_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2234_5f94661316_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = _Cell("nodeName")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2235_c0d4f60c97_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2235_c0d4f60c97_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("children")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2236_4678a28fb0_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2236_4678a28fb0_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l2234_5f94661316_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l2228_f8682416b5_1.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell("factories")
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_23, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l2237_6750f387a5_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l2237_6750f387a5_25)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_27 = local_t2p_l2237_6750f387a5_25
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = "get"
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_29,))
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_28, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l2238_9b79c57cb6_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l2238_9b79c57cb6_32)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_34 = local_t2p_l2237_6750f387a5_25
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l2238_9b79c57cb6_32
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_35, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l2239_37526dad64_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l2239_37526dad64_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l2239_37526dad64_38
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l2237_6750f387a5_25
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l2238_9b79c57cb6_32
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            with _roots.heap.scope_context:
                                try:
                                    value_46 = local_t2p_l2233_2bdeed0a57_6.get()
                                    value_47 = _Cell(value_46)
                                    value_48 = _Vector([value_47], 1)
                                    local_t2p_l2240_ef94eb23d6_48 = _roots.bind(_Cell(value_48))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = _roots.keep(local_t2p_l2240_ef94eb23d6_48)
                                value_51 = value_50
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_41, value_43, value_45, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = value_53
                        local_t2p_l2241_fc2f39dc5b_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2241_fc2f39dc5b_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l2241_fc2f39dc5b_54
                    value_57 = value_56.tag
                    value_58 = value_57 == 0
                    value_59 = value_58
                    if not value_58:
                        value_60 = local_t2p_l2241_fc2f39dc5b_54
                        value_61 = value_60.tag
                        value_62 = value_61 == 1
                        value_59 = value_62
                    if value_59:
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_64)
                        value_63 = value_64
                    else:
                        value_65 = local_t2p_l2241_fc2f39dc5b_54
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("definition")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_63 = value_68
                    value_69 = _roots.keep(value_63)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_70)
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l2234_5f94661316_10
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                with _roots.heap.scope_context:
                    try:
                        value_76 = 0.0
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_76,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_75, value_80)
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_84)
                if value_85:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_86 = 0.0
                                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_86,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_88)
                            value_89 = value_88
                        _roots.operands[0].append(value_89)
                        return value_89
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l2235_c0d4f60c97_14
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l2233_2bdeed0a57_6.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_93)
                value_95 = value_94 + ""
                value_96 = "factory:" + value_95
                value_97 = value_96
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_97,))
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_99)
            except (_Return, _Thrown) as _stmt_error:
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
                value_101 = local_t2p_l2236_4678a28fb0_18
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_103 = _Vector([], 0)
                                        local_t2p_l2242_5801068fa5_103 = _roots.bind(_Cell(value_103))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_105 = _roots.keep(local_t2p_l2242_5801068fa5_103)
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        def value_107():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_108 = local_t2p_l2228_f8682416b5_1.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell("records")
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_109, value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    local_t2p_l2243_4c84cda429_111 = value_111
                                                    _roots.scopes[-1].append(local_t2p_l2243_4c84cda429_111)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_113 = local_t2p_l2243_4c84cda429_111
                                                    value_114 = _Cell(value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = "entries"
                                                    value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_115,))
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_114, value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    local_t2p_l2244_fba5a58686_118 = value_118
                                                    _roots.scopes[-1].append(local_t2p_l2244_fba5a58686_118)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_120 = local_t2p_l2243_4c84cda429_111
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = local_t2p_l2244_fba5a58686_118
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_121, value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    local_t2p_l2245_ae922251fc_124 = value_124
                                                    _roots.scopes[-1].append(local_t2p_l2245_ae922251fc_124)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_126 = local_t2p_l2245_ae922251fc_124
                                                value_127 = _Cell(value_126)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = local_t2p_l2243_4c84cda429_111
                                                value_129 = _Cell(value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = local_t2p_l2244_fba5a58686_118
                                                value_131 = _Cell(value_130)
                                                _stmt_stack[-1].append(value_131)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_132 = _Vector([], 0)
                                                        local_t2p_l2246_14a87b5388_132 = _roots.bind(_Cell(value_132))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_134 = _roots.keep(local_t2p_l2246_14a87b5388_132)
                                                    value_135 = value_134
                                                value_136 = _Cell(value_135)
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_127, value_129, value_131, value_136)
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = value_137
                                            return value_138
                                        value_139 = _roots.keep(value_107())
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_106, value_140)
                                    value_142 = _roots.keep(local_t2p_l2242_5801068fa5_103)
                                    value_143 = value_142
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_144)
                                _stmt_stack[-1].append(value_145)
                                local_t2p_l2247_5465214602_145 = value_145
                                _roots.scopes[-1].append(local_t2p_l2247_5465214602_145)
                            _stmt_stack.append([])
                            try:
                                value_147 = local_t2p_l2247_5465214602_145
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = "filter"
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_149,))
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_148, value_151)
                                _stmt_stack[-1].append(value_152)
                                local_t2p_l2248_74cce6a289_152 = value_152
                                _roots.scopes[-1].append(local_t2p_l2248_74cce6a289_152)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_154 = local_t2p_l2247_5465214602_145
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l2248_74cce6a289_152
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_155, value_157)
                                _stmt_stack[-1].append(value_158)
                                local_t2p_l2249_a7ee77522f_158 = value_158
                                _roots.scopes[-1].append(local_t2p_l2249_a7ee77522f_158)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_160 = local_t2p_l2249_a7ee77522f_158
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = local_t2p_l2247_5465214602_145
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l2248_74cce6a289_152
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_166 = _Cell("")
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell("([,candidate])=>candidate.spec!==void 0&&candidate.parent===nodeName")
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(False)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(True)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = local_t2p_l2227_2bd3d90331_0.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = local_t2p_l2235_c0d4f60c97_14
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    def value_175(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_48257737a064.fn_resource_0_mjs_t2p_call_16285____a596a70601(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_176 = capture0.get()
                                            value_177 = _Cell(value_176)
                                            value_178 = capture1.get()
                                            value_179 = _Cell(value_178)
                                            return value_175(value_177, value_179)
                                        return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_16285____a596a70601, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_16285____a596a70601), (state, capture0, capture1,))
                                    value_180 = _roots.keep(value_175(value_172, value_174))
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_166, value_167, value_168, value_169, value_170, value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _roots.keep(_Vector([value_183], 1))
                                    local_t2p_l2250_bc78649bad_184 = _roots.bind(_Cell(value_184))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_186 = _roots.keep(local_t2p_l2250_bc78649bad_184)
                                value_187 = value_186
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_161, value_163, value_165, value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = value_189
                        local_t2p_l2251_949fac3eb5_190 = value_190
                        _roots.scopes[-1].append(local_t2p_l2251_949fac3eb5_190)
                    _stmt_stack.append([])
                    try:
                        value_192 = local_t2p_l2251_949fac3eb5_190
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = "flatMap"
                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_194,))
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_193, value_196)
                        _stmt_stack[-1].append(value_197)
                        local_t2p_l2252_a76c7c5586_197 = value_197
                        _roots.scopes[-1].append(local_t2p_l2252_a76c7c5586_197)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_199 = local_t2p_l2251_949fac3eb5_190
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = local_t2p_l2252_a76c7c5586_197
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_200, value_202)
                        _stmt_stack[-1].append(value_203)
                        local_t2p_l2253_3096a5c0b8_203 = value_203
                        _roots.scopes[-1].append(local_t2p_l2253_3096a5c0b8_203)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_205 = local_t2p_l2253_3096a5c0b8_203
                    value_206 = _Cell(value_205)
                    _stmt_stack[-1].append(value_206)
                    value_207 = local_t2p_l2251_949fac3eb5_190
                    value_208 = _Cell(value_207)
                    _stmt_stack[-1].append(value_208)
                    value_209 = local_t2p_l2252_a76c7c5586_197
                    value_210 = _Cell(value_209)
                    _stmt_stack[-1].append(value_210)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_211 = _Cell("")
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(1.0)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell("([child])=>{const node=buildSlot(child,new Set([nodeName]));return node===void 0?[]:[node]}")
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell(False)
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(True)
                            _stmt_stack[-1].append(value_215)
                            value_216 = local_t2p_l2227_2bd3d90331_0.get()
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = local_t2p_l2229_0b4e5c2943_2.get()
                            _stmt_stack[-1].append(value_218)
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = local_t2p_l2235_c0d4f60c97_14
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            def value_222(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_16363____187eba57eb(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_223 = capture0.get()
                                    value_224 = _Cell(value_223)
                                    value_225 = capture1.get()
                                    value_226 = _Cell(value_225)
                                    value_227 = capture2.get()
                                    value_228 = _Cell(value_227)
                                    return value_222(value_224, value_226, value_228)
                                return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_16363____187eba57eb, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_16363____187eba57eb), (state, capture0, capture1, capture2,))
                            value_229 = _roots.keep(value_222(value_217, value_219, value_221))
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_211, value_212, value_213, value_214, value_215, value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _roots.keep(_Vector([value_232], 1))
                            local_t2p_l2254_daef655804_233 = _roots.bind(_Cell(value_233))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_235 = _roots.keep(local_t2p_l2254_daef655804_233)
                        value_236 = value_235
                    value_237 = _Cell(value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_206, value_208, value_210, value_237)
                    _stmt_stack[-1].append(value_238)
                    value_239 = value_238
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_240)
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_242 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_242)
                        local_t2p_l2255_f5ea7e0899_242 = value_242
                        _roots.scopes[-1].append(local_t2p_l2255_f5ea7e0899_242)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_244 = local_t2p_l2255_f5ea7e0899_242
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell("type")
                        _stmt_stack[-1].append(value_246)
                        value_247 = "factory"
                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_247,))
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_245, value_246, value_249)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_251 = local_t2p_l2255_f5ea7e0899_242
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell("name")
                        _stmt_stack[-1].append(value_253)
                        value_254 = local_t2p_l2233_2bdeed0a57_6.get()
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_252, value_253, value_255)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_257 = local_t2p_l2255_f5ea7e0899_242
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell("scope")
                        _stmt_stack[-1].append(value_259)
                        value_260 = local_t2p_l2234_5f94661316_10
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("scope")
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_263, value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_258, value_259, value_266)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_268 = local_t2p_l2255_f5ea7e0899_242
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = local_t2p_l2234_5f94661316_10
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell("registrant")
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_273, value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell(value_275)
                        _stmt_stack[-1].append(value_276)
                        with _roots.heap.scope_context:
                            try:
                                value_277 = 0.0
                                value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_277,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_279)
                            value_280 = value_279
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_276, value_281)
                        value_283 = value_282
                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_283,))
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_285)
                        if value_286:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_288 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_288)
                                    local_t2p_l2256_ff1c995bc5_288 = value_288
                                    _roots.scopes[-1].append(local_t2p_l2256_ff1c995bc5_288)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_290 = local_t2p_l2256_ff1c995bc5_288
                                value_291 = value_290
                            value_287 = value_291
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_292 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_292)
                                    local_t2p_l2257_6d9a03741a_292 = value_292
                                    _roots.scopes[-1].append(local_t2p_l2257_6d9a03741a_292)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_294 = local_t2p_l2257_6d9a03741a_292
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = local_t2p_l2234_5f94661316_10
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_300, value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_295, value_296, value_303)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_305 = local_t2p_l2257_6d9a03741a_292
                                value_306 = value_305
                            value_287 = value_306
                        value_307 = _Cell(value_287)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_269, value_307)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_309 = local_t2p_l2255_f5ea7e0899_242
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("children")
                        _stmt_stack[-1].append(value_311)
                        value_312 = local_t2p_l2236_4678a28fb0_18
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_310, value_311, value_315)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_317 = local_t2p_l2255_f5ea7e0899_242
                    value_318 = value_317
                _roots.operands[0].append(value_318)
                return value_318
            except (_Return, _Thrown) as _stmt_error:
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
                value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_319)
                return value_319
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7 = False
def fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7(state, local_t2p_l2315_05af16211f_0, local_t2p_l2316_c84f0e425d_1, local_t2p_l2317_ae34ba79f8_2, local_t2p_l2318_98d28950ba_3, local_t2p_l2319_1924a1e5c4_4, local_t2p_l2320_6cf7db83e5_5):
    "Generated function: fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7"
    global _linked_fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_16973____ee9e0d36a7 = True
    with state._heap.frame(state, (local_t2p_l2315_05af16211f_0, local_t2p_l2316_c84f0e425d_1, local_t2p_l2317_ae34ba79f8_2, local_t2p_l2318_98d28950ba_3, local_t2p_l2319_1924a1e5c4_4, local_t2p_l2320_6cf7db83e5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2315_05af16211f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2316_c84f0e425d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2320_6cf7db83e5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2317_ae34ba79f8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2318_98d28950ba_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2320_6cf7db83e5_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_16973____989c87498f(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_17073____0dcd105336 = False
def fn_resource_0_mjs_t2p_call_17073____0dcd105336(state, local_t2p_l2383_20d39dd500_0, local_t2p_l2384_b454300488_1, local_t2p_l2385_29702a686e_2, local_t2p_l2386_da0dc383be_3, local_t2p_l2387_6edb331aa4_4):
    "Generated function: fn_resource_0_mjs_t2p_call_17073____0dcd105336"
    global _linked_fn_resource_0_mjs_t2p_call_17073____0dcd105336, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_17073____0dcd105336:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_17073____0dcd105336 = True
    with state._heap.frame(state, (local_t2p_l2383_20d39dd500_0, local_t2p_l2384_b454300488_1, local_t2p_l2385_29702a686e_2, local_t2p_l2386_da0dc383be_3, local_t2p_l2387_6edb331aa4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2383_20d39dd500_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2384_b454300488_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2385_29702a686e_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2386_da0dc383be_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2387_6edb331aa4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_17073____ffe20f7606(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8 = False
def fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8(state, local_t2p_l2473_648257109e_0, local_t2p_l2474_9d82f96cae_1, local_t2p_l2475_4c16e8c6e2_2, local_t2p_l2476_09940a1f15_3, local_t2p_l2477_e40d9d8c69_4):
    "Generated function: fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8"
    global _linked_fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_17386____f5e5a9a7f8 = True
    with state._heap.frame(state, (local_t2p_l2473_648257109e_0, local_t2p_l2474_9d82f96cae_1, local_t2p_l2475_4c16e8c6e2_2, local_t2p_l2476_09940a1f15_3, local_t2p_l2477_e40d9d8c69_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2473_648257109e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2474_9d82f96cae_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2475_4c16e8c6e2_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2476_09940a1f15_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2477_e40d9d8c69_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_method_17386____7547bd2c9b(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_18288____6b45d7c848 = False
def fn_resource_0_mjs_t2p_method_18288____6b45d7c848(state, local_t2p_l2627_8f038299e1_0, local_t2p_l2628_bf5bed9e6d_1, local_t2p_l2629_622a57bfde_2, local_t2p_l2630_9eb1e8ccca_3, local_t2p_l2631_8bbb6d3601_4):
    "Generated function: fn_resource_0_mjs_t2p_method_18288____6b45d7c848"
    global _linked_fn_resource_0_mjs_t2p_method_18288____6b45d7c848, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_18288____6b45d7c848:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_18288____6b45d7c848 = True
    with state._heap.frame(state, (local_t2p_l2627_8f038299e1_0, local_t2p_l2628_bf5bed9e6d_1, local_t2p_l2629_622a57bfde_2, local_t2p_l2630_9eb1e8ccca_3, local_t2p_l2631_8bbb6d3601_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2631_8bbb6d3601_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = 0.0
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_8,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_7, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_18)
                        raise _Return(value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = _Cell("Object")
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(True)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_19, value_20)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l2632_1064e526d8_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l2632_1064e526d8_21)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_23 = local_t2p_l2632_1064e526d8_21
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = "keys"
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_25,))
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_24, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l2633_f1f79225a8_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l2633_f1f79225a8_28)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_30 = local_t2p_l2632_1064e526d8_21
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l2633_f1f79225a8_28
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_31, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l2634_62fc095f2f_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l2634_62fc095f2f_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l2634_62fc095f2f_34
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l2632_1064e526d8_21
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l2633_f1f79225a8_28
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l2631_8bbb6d3601_4.get()
                                    value_43 = _Cell(value_42)
                                    value_44 = _Vector([value_43], 1)
                                    local_t2p_l2635_bd99457d47_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = _roots.keep(local_t2p_l2635_bd99457d47_44)
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_37, value_39, value_41, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l2636_043cf7a3dc_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l2636_043cf7a3dc_52.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(0.0)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_55, value_56)
                        local_t2p_l2637_e1b25702c3_57 = value_57
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_59 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_61 = local_t2p_l2637_e1b25702c3_57
                                            value_62 = value_61 >= 0.0
                                            value_63 = value_62
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_63:
                                            break
                                        try:
                                            def value_64():
                                                nonlocal local_t2p_l2637_e1b25702c3_57
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l2636_043cf7a3dc_52.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = local_t2p_l2637_e1b25702c3_57
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_66, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_70)
                                                        local_t2p_l2638_aeecc47dc1_71 = value_71
                                                    with _roots.heap.statement_context:
                                                        value_73 = _Cell("childRec")
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell(False)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_73, value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        local_t2p_l2639_5ac30c922b_75 = value_75
                                                        _roots.scopes[-1].append(local_t2p_l2639_5ac30c922b_75)
                                                    with _roots.heap.statement_context:
                                                        value_77 = _Cell("doomed")
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _Cell(False)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_77, value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        local_t2p_l2640_114ba95d4a_79 = value_79
                                                        _roots.scopes[-1].append(local_t2p_l2640_114ba95d4a_79)
                                                    with _roots.heap.statement_context:
                                                        value_81 = local_t2p_l2639_5ac30c922b_75
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_83 = local_t2p_l2630_9eb1e8ccca_3.get()
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = _Cell("records")
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_84, value_85)
                                                                _stmt_stack[-1].append(value_86)
                                                                local_t2p_l2641_2af6a898cf_86 = value_86
                                                                _roots.scopes[-1].append(local_t2p_l2641_2af6a898cf_86)
                                                            with _roots.heap.statement_context:
                                                                value_88 = local_t2p_l2641_2af6a898cf_86
                                                                value_89 = _Cell(value_88)
                                                                _stmt_stack[-1].append(value_89)
                                                                value_90 = "get"
                                                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_90,))
                                                                _stmt_stack[-1].append(value_91)
                                                                value_92 = _Cell(value_91)
                                                                _stmt_stack[-1].append(value_92)
                                                                value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_89, value_92)
                                                                _stmt_stack[-1].append(value_93)
                                                                local_t2p_l2642_8807389f7f_93 = value_93
                                                                _roots.scopes[-1].append(local_t2p_l2642_8807389f7f_93)
                                                            with _roots.heap.statement_context:
                                                                value_95 = local_t2p_l2641_2af6a898cf_86
                                                                value_96 = _Cell(value_95)
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = local_t2p_l2642_8807389f7f_93
                                                                value_98 = _Cell(value_97)
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_96, value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                local_t2p_l2643_b630276fe1_99 = value_99
                                                                _roots.scopes[-1].append(local_t2p_l2643_b630276fe1_99)
                                                            value_101 = local_t2p_l2643_b630276fe1_99
                                                            value_102 = _Cell(value_101)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = local_t2p_l2641_2af6a898cf_86
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = local_t2p_l2642_8807389f7f_93
                                                            value_106 = _Cell(value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_107 = local_t2p_l2638_aeecc47dc1_71
                                                                    value_108 = value_107
                                                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_108,))
                                                                    value_110 = _Cell(value_109)
                                                                    value_111 = _Vector([value_110], 1)
                                                                    local_t2p_l2644_0ead6f4b59_111 = _roots.bind(_Cell(value_111))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_113 = _roots.keep(local_t2p_l2644_0ead6f4b59_111)
                                                                value_114 = value_113
                                                            value_115 = _Cell(value_114)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_102, value_104, value_106, value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = value_116
                                                        value_118 = _Cell(value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_118)
                                                    with _roots.heap.statement_context:
                                                        value_120 = local_t2p_l2639_5ac30c922b_75
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_123)
                                                        value_125 = not (value_124)
                                                        value_126 = value_125
                                                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_126,))
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_128)
                                                        if value_129:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_130 = local_t2p_l2640_114ba95d4a_79
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = local_t2p_l2639_5ac30c922b_75
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell("entries")
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_135, value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_138)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_140 = local_t2p_l2639_5ac30c922b_75
                                                                value_141 = _Cell(value_140)
                                                                _stmt_stack[-1].append(value_141)
                                                                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                                                                _stmt_stack[-1].append(value_142)
                                                                local_t2p_l2645_da16324bab_142 = value_142
                                                                _roots.scopes[-1].append(local_t2p_l2645_da16324bab_142)
                                                            try:
                                                                value_144 = "spec"
                                                                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_144,))
                                                                local_t2p_l2646_8ecc23b773_145 = value_145
                                                                _roots.scopes[-1].append(local_t2p_l2646_8ecc23b773_145)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_147 = 0.0
                                                                            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_147,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_149)
                                                                        value_150 = value_149
                                                                    local_t2p_l2647_a934dd05c8_150 = value_150
                                                                    _roots.scopes[-1].append(local_t2p_l2647_a934dd05c8_150)
                                                                with _roots.heap.statement_context:
                                                                    value_152 = local_t2p_l2645_da16324bab_142
                                                                    value_153 = _Cell(value_152)
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = local_t2p_l2646_8ecc23b773_145
                                                                    value_155 = _Cell(value_154)
                                                                    _stmt_stack[-1].append(value_155)
                                                                    value_156 = local_t2p_l2647_a934dd05c8_150
                                                                    value_157 = _Cell(value_156)
                                                                    _stmt_stack[-1].append(value_157)
                                                                    value_158 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_153, value_155, value_157, value_158)
                                                                value_160 = local_t2p_l2647_a934dd05c8_150
                                                                value_161 = value_160
                                                            value_162 = _roots.keep(value_161)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_163 = local_t2p_l2639_5ac30c922b_75
                                                                value_164 = _Cell(value_163)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                local_t2p_l2648_5156f2e91c_165 = value_165
                                                                _roots.scopes[-1].append(local_t2p_l2648_5156f2e91c_165)
                                                            try:
                                                                value_167 = "declaredBy"
                                                                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_167,))
                                                                local_t2p_l2649_3240fbff18_168 = value_168
                                                                _roots.scopes[-1].append(local_t2p_l2649_3240fbff18_168)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_170 = 0.0
                                                                            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_170,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_172)
                                                                        value_173 = value_172
                                                                    local_t2p_l2650_281953fed8_173 = value_173
                                                                    _roots.scopes[-1].append(local_t2p_l2650_281953fed8_173)
                                                                with _roots.heap.statement_context:
                                                                    value_175 = local_t2p_l2648_5156f2e91c_165
                                                                    value_176 = _Cell(value_175)
                                                                    _stmt_stack[-1].append(value_176)
                                                                    value_177 = local_t2p_l2649_3240fbff18_168
                                                                    value_178 = _Cell(value_177)
                                                                    _stmt_stack[-1].append(value_178)
                                                                    value_179 = local_t2p_l2650_281953fed8_173
                                                                    value_180 = _Cell(value_179)
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    value_182 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_176, value_178, value_180, value_181)
                                                                value_183 = local_t2p_l2650_281953fed8_173
                                                                value_184 = value_183
                                                            value_185 = _roots.keep(value_184)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_186 = local_t2p_l2639_5ac30c922b_75
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                local_t2p_l2651_f2b469e316_188 = value_188
                                                                _roots.scopes[-1].append(local_t2p_l2651_f2b469e316_188)
                                                            try:
                                                                value_190 = "parent"
                                                                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_190,))
                                                                local_t2p_l2652_4b7793be90_191 = value_191
                                                                _roots.scopes[-1].append(local_t2p_l2652_4b7793be90_191)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_193 = 0.0
                                                                            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_193,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_195)
                                                                        value_196 = value_195
                                                                    local_t2p_l2653_ba879553c1_196 = value_196
                                                                    _roots.scopes[-1].append(local_t2p_l2653_ba879553c1_196)
                                                                with _roots.heap.statement_context:
                                                                    value_198 = local_t2p_l2651_f2b469e316_188
                                                                    value_199 = _Cell(value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = local_t2p_l2652_4b7793be90_191
                                                                    value_201 = _Cell(value_200)
                                                                    _stmt_stack[-1].append(value_201)
                                                                    value_202 = local_t2p_l2653_ba879553c1_196
                                                                    value_203 = _Cell(value_202)
                                                                    _stmt_stack[-1].append(value_203)
                                                                    value_204 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_199, value_201, value_203, value_204)
                                                                value_206 = local_t2p_l2653_ba879553c1_196
                                                                value_207 = value_206
                                                            value_208 = _roots.keep(value_207)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_209 = local_t2p_l2639_5ac30c922b_75
                                                                value_210 = _Cell(value_209)
                                                                _stmt_stack[-1].append(value_210)
                                                                value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210)
                                                                _stmt_stack[-1].append(value_211)
                                                                local_t2p_l2654_20bcddf4ad_211 = value_211
                                                                _roots.scopes[-1].append(local_t2p_l2654_20bcddf4ad_211)
                                                            try:
                                                                value_213 = "declarationEpoch"
                                                                value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_213,))
                                                                local_t2p_l2655_b827e3bef0_214 = value_214
                                                                _roots.scopes[-1].append(local_t2p_l2655_b827e3bef0_214)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_216 = local_t2p_l2654_20bcddf4ad_211
                                                                    value_217 = _Cell(value_216)
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = local_t2p_l2655_b827e3bef0_214
                                                                    value_219 = _Cell(value_218)
                                                                    _stmt_stack[-1].append(value_219)
                                                                    value_220 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_217, value_219)
                                                                    _stmt_stack[-1].append(value_220)
                                                                    local_t2p_l2656_ad7650555a_220 = value_220
                                                                    _roots.scopes[-1].append(local_t2p_l2656_ad7650555a_220)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_222 = local_t2p_l2656_ad7650555a_220
                                                                        value_223 = _Cell(value_222)
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = 1.0
                                                                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_224,))
                                                                        _stmt_stack[-1].append(value_225)
                                                                        value_226 = _Cell(value_225)
                                                                        _stmt_stack[-1].append(value_226)
                                                                        value_227 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_223, value_226)
                                                                        _stmt_stack[-1].append(value_227)
                                                                        local_t2p_l2657_81f0b54e1b_227 = value_227
                                                                        _roots.scopes[-1].append(local_t2p_l2657_81f0b54e1b_227)
                                                                    with _roots.heap.statement_context:
                                                                        value_229 = local_t2p_l2654_20bcddf4ad_211
                                                                        value_230 = _Cell(value_229)
                                                                        _stmt_stack[-1].append(value_230)
                                                                        value_231 = local_t2p_l2655_b827e3bef0_214
                                                                        value_232 = _Cell(value_231)
                                                                        _stmt_stack[-1].append(value_232)
                                                                        value_233 = local_t2p_l2657_81f0b54e1b_227
                                                                        value_234 = _Cell(value_233)
                                                                        _stmt_stack[-1].append(value_234)
                                                                        value_235 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_235)
                                                                        value_236 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_230, value_232, value_234, value_235)
                                                                    value_237 = local_t2p_l2657_81f0b54e1b_227
                                                                    value_238 = value_237
                                                                value_239 = _roots.keep(value_238)
                                                            value_240 = _roots.keep(value_239)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_241 = local_t2p_l2639_5ac30c922b_75
                                                                value_242 = _Cell(value_241)
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                local_t2p_l2658_93bafbe743_243 = value_243
                                                                _roots.scopes[-1].append(local_t2p_l2658_93bafbe743_243)
                                                            try:
                                                                value_245 = "entries"
                                                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_245,))
                                                                local_t2p_l2659_61be9619bc_246 = value_246
                                                                _roots.scopes[-1].append(local_t2p_l2659_61be9619bc_246)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_248 = local_t2p_l2628_bf5bed9e6d_1.get()
                                                                    _stmt_stack[-1].append(value_248)
                                                                    value_249 = _Cell(value_248)
                                                                    _stmt_stack[-1].append(value_249)
                                                                    value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249)
                                                                    _stmt_stack[-1].append(value_250)
                                                                    local_t2p_l2660_ddefda8e71_250 = value_250
                                                                    _roots.scopes[-1].append(local_t2p_l2660_ddefda8e71_250)
                                                                with _roots.heap.statement_context:
                                                                    value_252 = local_t2p_l2658_93bafbe743_243
                                                                    value_253 = _Cell(value_252)
                                                                    _stmt_stack[-1].append(value_253)
                                                                    value_254 = local_t2p_l2659_61be9619bc_246
                                                                    value_255 = _Cell(value_254)
                                                                    _stmt_stack[-1].append(value_255)
                                                                    value_256 = local_t2p_l2660_ddefda8e71_250
                                                                    value_257 = _Cell(value_256)
                                                                    _stmt_stack[-1].append(value_257)
                                                                    value_258 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_258)
                                                                    value_259 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_253, value_255, value_257, value_258)
                                                                value_260 = local_t2p_l2660_ddefda8e71_250
                                                                value_261 = value_260
                                                            value_262 = _roots.keep(value_261)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_263 = local_t2p_l2630_9eb1e8ccca_3.get()
                                                                local_t2p_l2661_654e6cf3ca_263 = value_263
                                                                _roots.scopes[-1].append(local_t2p_l2661_654e6cf3ca_263)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_265 = local_t2p_l2661_654e6cf3ca_263
                                                                value_266 = _Cell(value_265)
                                                                _stmt_stack[-1].append(value_266)
                                                                value_267 = "markDirty"
                                                                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_267,))
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = _Cell(value_268)
                                                                _stmt_stack[-1].append(value_269)
                                                                value_270 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_266, value_269)
                                                                _stmt_stack[-1].append(value_270)
                                                                local_t2p_l2662_8ee177aea1_270 = value_270
                                                                _roots.scopes[-1].append(local_t2p_l2662_8ee177aea1_270)
                                                            with _roots.heap.statement_context:
                                                                value_272 = local_t2p_l2661_654e6cf3ca_263
                                                                value_273 = _Cell(value_272)
                                                                _stmt_stack[-1].append(value_273)
                                                                value_274 = local_t2p_l2662_8ee177aea1_270
                                                                value_275 = _Cell(value_274)
                                                                _stmt_stack[-1].append(value_275)
                                                                value_276 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_273, value_275)
                                                                _stmt_stack[-1].append(value_276)
                                                                local_t2p_l2663_5073f6205c_276 = value_276
                                                                _roots.scopes[-1].append(local_t2p_l2663_5073f6205c_276)
                                                            value_278 = local_t2p_l2663_5073f6205c_276
                                                            value_279 = _Cell(value_278)
                                                            _stmt_stack[-1].append(value_279)
                                                            value_280 = local_t2p_l2661_654e6cf3ca_263
                                                            value_281 = _Cell(value_280)
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = local_t2p_l2662_8ee177aea1_270
                                                            value_283 = _Cell(value_282)
                                                            _stmt_stack[-1].append(value_283)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_284 = local_t2p_l2638_aeecc47dc1_71
                                                                    value_285 = value_284
                                                                    value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_285,))
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = _Cell(value_286)
                                                                    _stmt_stack[-1].append(value_287)
                                                                    value_288 = local_t2p_l2639_5ac30c922b_75
                                                                    value_289 = _Cell(value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                                                    _stmt_stack[-1].append(value_290)
                                                                    value_291 = _Cell(value_290)
                                                                    _stmt_stack[-1].append(value_291)
                                                                    value_292 = _roots.keep(_Vector([value_287, value_291], 2))
                                                                    local_t2p_l2664_55074d5486_292 = _roots.bind(_Cell(value_292))
                                                                value_294 = _roots.keep(local_t2p_l2664_55074d5486_292)
                                                                value_295 = value_294
                                                            value_296 = _Cell(value_295)
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_279, value_281, value_283, value_296)
                                                            _stmt_stack[-1].append(value_297)
                                                            value_298 = value_297
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_299 = local_t2p_l2630_9eb1e8ccca_3.get()
                                                                local_t2p_l2665_801c35dd20_299 = value_299
                                                                _roots.scopes[-1].append(local_t2p_l2665_801c35dd20_299)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_301 = local_t2p_l2665_801c35dd20_299
                                                                value_302 = _Cell(value_301)
                                                                _stmt_stack[-1].append(value_302)
                                                                value_303 = "notifyDeclaration"
                                                                value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_303,))
                                                                _stmt_stack[-1].append(value_304)
                                                                value_305 = _Cell(value_304)
                                                                _stmt_stack[-1].append(value_305)
                                                                value_306 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_302, value_305)
                                                                _stmt_stack[-1].append(value_306)
                                                                local_t2p_l2666_8a1fe421eb_306 = value_306
                                                                _roots.scopes[-1].append(local_t2p_l2666_8a1fe421eb_306)
                                                            with _roots.heap.statement_context:
                                                                value_308 = local_t2p_l2665_801c35dd20_299
                                                                value_309 = _Cell(value_308)
                                                                _stmt_stack[-1].append(value_309)
                                                                value_310 = local_t2p_l2666_8a1fe421eb_306
                                                                value_311 = _Cell(value_310)
                                                                _stmt_stack[-1].append(value_311)
                                                                value_312 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_309, value_311)
                                                                _stmt_stack[-1].append(value_312)
                                                                local_t2p_l2667_ed06f3093e_312 = value_312
                                                                _roots.scopes[-1].append(local_t2p_l2667_ed06f3093e_312)
                                                            value_314 = local_t2p_l2667_ed06f3093e_312
                                                            value_315 = _Cell(value_314)
                                                            _stmt_stack[-1].append(value_315)
                                                            value_316 = local_t2p_l2665_801c35dd20_299
                                                            value_317 = _Cell(value_316)
                                                            _stmt_stack[-1].append(value_317)
                                                            value_318 = local_t2p_l2666_8a1fe421eb_306
                                                            value_319 = _Cell(value_318)
                                                            _stmt_stack[-1].append(value_319)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_320 = local_t2p_l2639_5ac30c922b_75
                                                                    value_321 = _Cell(value_320)
                                                                    _stmt_stack[-1].append(value_321)
                                                                    value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321)
                                                                    _stmt_stack[-1].append(value_322)
                                                                    value_323 = _Cell(value_322)
                                                                    _stmt_stack[-1].append(value_323)
                                                                    value_324 = _roots.keep(_Vector([value_323], 1))
                                                                    local_t2p_l2668_88db75a495_324 = _roots.bind(_Cell(value_324))
                                                                value_326 = _roots.keep(local_t2p_l2668_88db75a495_324)
                                                                value_327 = value_326
                                                            value_328 = _Cell(value_327)
                                                            _stmt_stack[-1].append(value_328)
                                                            value_329 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_315, value_317, value_319, value_328)
                                                            _stmt_stack[-1].append(value_329)
                                                            value_330 = value_329
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_331 = local_t2p_l2640_114ba95d4a_79
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                value_334 = _Cell(value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                local_t2p_l2669_51c0d98159_335 = _roots.bind(_Cell(value_335))
                                                            with _roots.heap.statement_context:
                                                                value_337 = local_t2p_l2669_51c0d98159_335.get()
                                                                _stmt_stack[-1].append(value_337)
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_339)
                                                                value_340 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_338, value_339)
                                                                local_t2p_l2670_63dc496705_340 = value_340
                                                            with _roots.heap.statement_context:
                                                                value_342 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_344 = local_t2p_l2670_63dc496705_340
                                                                                    value_345 = value_344 >= 0.0
                                                                                    value_346 = value_345
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_346:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_347 = local_t2p_l2669_51c0d98159_335.get()
                                                                                            _stmt_stack[-1].append(value_347)
                                                                                            value_348 = _Cell(value_347)
                                                                                            _stmt_stack[-1].append(value_348)
                                                                                            value_349 = local_t2p_l2670_63dc496705_340
                                                                                            value_350 = _Cell(value_349)
                                                                                            _stmt_stack[-1].append(value_350)
                                                                                            value_351 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_348, value_350)
                                                                                            _stmt_stack[-1].append(value_351)
                                                                                            local_t2p_l2671_a152dd866f_351 = _roots.bind(_Cell(value_351))
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_353():
                                                                                                nonlocal local_t2p_l2637_e1b25702c3_57, local_t2p_l2638_aeecc47dc1_71, local_t2p_l2670_63dc496705_340
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_354 = local_t2p_l2630_9eb1e8ccca_3.get()
                                                                                                        local_t2p_l2672_71cba14d80_354 = value_354
                                                                                                        _roots.scopes[-1].append(local_t2p_l2672_71cba14d80_354)
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_356 = local_t2p_l2672_71cba14d80_354
                                                                                                        value_357 = _Cell(value_356)
                                                                                                        _stmt_stack[-1].append(value_357)
                                                                                                        value_358 = "releaseEntry"
                                                                                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_358,))
                                                                                                        _stmt_stack[-1].append(value_359)
                                                                                                        value_360 = _Cell(value_359)
                                                                                                        _stmt_stack[-1].append(value_360)
                                                                                                        value_361 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_357, value_360)
                                                                                                        _stmt_stack[-1].append(value_361)
                                                                                                        local_t2p_l2673_d95e56851b_361 = value_361
                                                                                                        _roots.scopes[-1].append(local_t2p_l2673_d95e56851b_361)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_363 = local_t2p_l2672_71cba14d80_354
                                                                                                        value_364 = _Cell(value_363)
                                                                                                        _stmt_stack[-1].append(value_364)
                                                                                                        value_365 = local_t2p_l2673_d95e56851b_361
                                                                                                        value_366 = _Cell(value_365)
                                                                                                        _stmt_stack[-1].append(value_366)
                                                                                                        value_367 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_364, value_366)
                                                                                                        _stmt_stack[-1].append(value_367)
                                                                                                        local_t2p_l2674_2ea4419074_367 = value_367
                                                                                                        _roots.scopes[-1].append(local_t2p_l2674_2ea4419074_367)
                                                                                                    value_369 = local_t2p_l2674_2ea4419074_367
                                                                                                    value_370 = _Cell(value_369)
                                                                                                    _stmt_stack[-1].append(value_370)
                                                                                                    value_371 = local_t2p_l2672_71cba14d80_354
                                                                                                    value_372 = _Cell(value_371)
                                                                                                    _stmt_stack[-1].append(value_372)
                                                                                                    value_373 = local_t2p_l2673_d95e56851b_361
                                                                                                    value_374 = _Cell(value_373)
                                                                                                    _stmt_stack[-1].append(value_374)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_375 = local_t2p_l2671_a152dd866f_351.get()
                                                                                                            value_376 = _Cell(value_375)
                                                                                                            value_377 = _Vector([value_376], 1)
                                                                                                            local_t2p_l2675_9c086e6359_377 = _roots.bind(_Cell(value_377))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_379 = _roots.keep(local_t2p_l2675_9c086e6359_377)
                                                                                                        value_380 = value_379
                                                                                                    value_381 = _Cell(value_380)
                                                                                                    _stmt_stack[-1].append(value_381)
                                                                                                    value_382 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_370, value_372, value_374, value_381)
                                                                                                    _stmt_stack[-1].append(value_382)
                                                                                                    value_383 = value_382
                                                                                                return value_383
                                                                                            value_384 = _roots.keep(value_353())
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_385 = local_t2p_l2669_51c0d98159_335.get()
                                                                                        _stmt_stack[-1].append(value_385)
                                                                                        value_386 = _Cell(value_385)
                                                                                        _stmt_stack[-1].append(value_386)
                                                                                        value_387 = local_t2p_l2670_63dc496705_340
                                                                                        value_388 = value_387 + 1.0
                                                                                        value_389 = _Cell(value_388)
                                                                                        _stmt_stack[-1].append(value_389)
                                                                                        value_390 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_386, value_389)
                                                                                        local_t2p_l2670_63dc496705_340 = value_390
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_343:
                                                                        if value_343.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l2676_d621fb9f8b_390 = _roots.bind(_Cell(value_343.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_392 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_394():
                                                                                                nonlocal local_t2p_l2637_e1b25702c3_57, local_t2p_l2638_aeecc47dc1_71, local_t2p_l2670_63dc496705_340
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_395 = local_t2p_l2669_51c0d98159_335.get()
                                                                                                    _stmt_stack[-1].append(value_395)
                                                                                                    value_396 = _Cell(value_395)
                                                                                                    _stmt_stack[-1].append(value_396)
                                                                                                    value_397 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_396)
                                                                                            value_394()
                                                                                        except _Thrown as value_393:
                                                                                            if value_393.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l2677_c0b0a795d2_397 = _roots.bind(_Cell(value_393.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_393:
                                                                                        value_392 = value_393
                                                                                    if not isinstance(value_392, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_392):
                                                                                                pass
                                                                                        except BaseException as value_393:
                                                                                            value_392 = value_393
                                                                                    if value_392 is not None:
                                                                                        raise value_392
                                                                                with _roots.heap.statement_context:
                                                                                    value_399 = local_t2p_l2676_d621fb9f8b_390.get()
                                                                                    _stmt_stack[-1].append(value_399)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_399, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_343:
                                                                    value_342 = value_343
                                                                if not isinstance(value_342, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_342):
                                                                            with _roots.heap.statement_context:
                                                                                value_400 = local_t2p_l2669_51c0d98159_335.get()
                                                                                _stmt_stack[-1].append(value_400)
                                                                                value_401 = _Cell(value_400)
                                                                                _stmt_stack[-1].append(value_401)
                                                                                value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_401)
                                                                    except BaseException as value_343:
                                                                        value_342 = value_343
                                                                if value_342 is not None:
                                                                    raise value_342
                                            value_64()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_403():
                                                nonlocal local_t2p_l2637_e1b25702c3_57
                                                _stmt_stack.append([])
                                                try:
                                                    value_404 = local_t2p_l2636_043cf7a3dc_52.get()
                                                    _stmt_stack[-1].append(value_404)
                                                    value_405 = _Cell(value_404)
                                                    _stmt_stack[-1].append(value_405)
                                                    value_406 = local_t2p_l2637_e1b25702c3_57
                                                    value_407 = value_406 + 1.0
                                                    value_408 = _Cell(value_407)
                                                    _stmt_stack[-1].append(value_408)
                                                    value_409 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_405, value_408)
                                                    local_t2p_l2637_e1b25702c3_57 = value_409
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_403()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_60:
                                if value_60.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2678_e604e47136_409 = _roots.bind(_Cell(value_60.value))
                                        with _roots.heap.statement_context:
                                            value_411 = None
                                            try:
                                                try:
                                                    def value_413():
                                                        nonlocal local_t2p_l2637_e1b25702c3_57
                                                        with _roots.heap.statement_context:
                                                            value_414 = local_t2p_l2636_043cf7a3dc_52.get()
                                                            _stmt_stack[-1].append(value_414)
                                                            value_415 = _Cell(value_414)
                                                            _stmt_stack[-1].append(value_415)
                                                            value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_415)
                                                    value_413()
                                                except _Thrown as value_412:
                                                    if value_412.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2679_6bc98fd03f_416 = _roots.bind(_Cell(value_412.value))
                                                    else:
                                                        raise
                                            except BaseException as value_412:
                                                value_411 = value_412
                                            if not isinstance(value_411, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_411):
                                                        pass
                                                except BaseException as value_412:
                                                    value_411 = value_412
                                            if value_411 is not None:
                                                raise value_411
                                        _stmt_stack.append([])
                                        try:
                                            value_418 = local_t2p_l2678_e604e47136_409.get()
                                            _stmt_stack[-1].append(value_418)
                                            raise _Thrown("_exception_1aae260824799b", value_418, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_60:
                            value_59 = value_60
                        if not isinstance(value_59, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_59):
                                    _stmt_stack.append([])
                                    try:
                                        value_419 = local_t2p_l2636_043cf7a3dc_52.get()
                                        _stmt_stack[-1].append(value_419)
                                        value_420 = _Cell(value_419)
                                        _stmt_stack[-1].append(value_420)
                                        value_421 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_420)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_60:
                                value_59 = value_60
                        if value_59 is not None:
                            raise value_59
            _stmt_stack.append([])
            try:
                value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_422)
                raise _Return(value_422)
            except (_Return, _Thrown) as _stmt_error:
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
